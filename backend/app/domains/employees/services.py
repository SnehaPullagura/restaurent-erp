from datetime import datetime, timezone
from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.exceptions import BadRequestException, ConflictException, NotFoundException
from app.domains.employees.models import AttendanceRecord, Employee, PayrollRun, Payslip, ShiftTemplate
from app.domains.employees.schemas import ClockInRequest, ClockOutRequest, EmployeeCreate, RunPayrollRequest


class WorkforceService:
    @staticmethod
    async def create_employee(db: AsyncSession, data: EmployeeCreate) -> Employee:
        existing = await db.execute(
            select(Employee).where(
                Employee.organization_id == data.organization_id,
                Employee.employee_code == data.employee_code.upper(),
                Employee.is_deleted == False,
            )
        )
        if existing.scalar_one_or_none():
            raise ConflictException(f"Employee with code '{data.employee_code}' already exists")

        emp = Employee(
            organization_id=data.organization_id,
            branch_id=data.branch_id,
            department_id=data.department_id,
            employee_code=data.employee_code.upper(),
            first_name=data.first_name,
            last_name=data.last_name,
            phone=data.phone,
            email=data.email,
            designation=data.designation,
            base_monthly_salary=data.base_monthly_salary,
            hourly_rate=data.hourly_rate,
            is_active=data.is_active,
        )
        db.add(emp)
        await db.commit()
        await db.refresh(emp)
        return emp

    @staticmethod
    async def list_employees(db: AsyncSession, branch_id: str) -> List[Employee]:
        query = select(Employee).where(Employee.branch_id == branch_id, Employee.is_deleted == False)
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def clock_in(db: AsyncSession, data: ClockInRequest) -> AttendanceRecord:
        today_date = datetime.now(timezone.utc).date()
        att = AttendanceRecord(
            employee_id=data.employee_id,
            branch_id=data.branch_id,
            date=today_date,
            clock_in_time=datetime.now(timezone.utc),
            status="PRESENT",
        )
        db.add(att)
        await db.commit()
        await db.refresh(att)
        return att

    @staticmethod
    async def clock_out(db: AsyncSession, data: ClockOutRequest) -> AttendanceRecord:
        query = select(AttendanceRecord).where(AttendanceRecord.id == data.attendance_id)
        res = await db.execute(query)
        att = res.scalar_one_or_none()
        if not att:
            raise NotFoundException("AttendanceRecord", data.attendance_id)

        now = datetime.now(timezone.utc)
        in_time = att.clock_in_time
        if in_time.tzinfo is None:
            in_time = in_time.replace(tzinfo=timezone.utc)

        att.clock_out_time = now
        diff_hours = (now - in_time).total_seconds() / 3600.0
        att.total_worked_hours = round(diff_hours, 2)
        att.overtime_hours = max(0.0, round(diff_hours - 8.0, 2))

        await db.commit()
        await db.refresh(att)
        return att

    @staticmethod
    async def run_monthly_payroll(db: AsyncSession, data: RunPayrollRequest) -> PayrollRun:
        emp_query = select(Employee).where(Employee.branch_id == data.branch_id, Employee.is_active == True)
        emp_res = await db.execute(emp_query)
        employees = list(emp_res.scalars().all())

        if not employees:
            raise BadRequestException("No active employees found for this branch")

        payroll = PayrollRun(
            organization_id=data.organization_id,
            branch_id=data.branch_id,
            month=data.month,
            year=data.year,
            status="APPROVED",
        )
        db.add(payroll)
        await db.flush()

        gross_sum = 0.0
        deductions_sum = 0.0
        net_sum = 0.0

        for emp in employees:
            base_sal = emp.base_monthly_salary
            allowances = 2000.0  # Standard food & travel allowance
            overtime_pay = 0.0
            statutory_deductions = round(base_sal * 0.12, 2)  # 12% PF / statutory tax
            net_sal = round(base_sal + allowances + overtime_pay - statutory_deductions, 2)

            gross_sum += (base_sal + allowances + overtime_pay)
            deductions_sum += statutory_deductions
            net_sum += net_sal

            payslip = Payslip(
                payroll_run_id=payroll.id,
                employee_id=emp.id,
                base_salary=base_sal,
                overtime_pay=overtime_pay,
                allowances=allowances,
                statutory_deductions=statutory_deductions,
                net_salary=net_sal,
                payment_status="PENDING",
            )
            db.add(payslip)

        payroll.total_gross_pay = round(gross_sum, 2)
        payroll.total_deductions = round(deductions_sum, 2)
        payroll.total_net_pay = round(net_sum, 2)

        await db.commit()
        query = select(PayrollRun).options(selectinload(PayrollRun.payslips)).where(PayrollRun.id == payroll.id)
        res = await db.execute(query)
        return res.scalar_one()
