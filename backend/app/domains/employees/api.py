from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.employees.schemas import (
    AttendanceResponse,
    ClockInRequest,
    ClockOutRequest,
    EmployeeCreate,
    EmployeeResponse,
    PayrollRunResponse,
    RunPayrollRequest,
)
from app.domains.employees.services import WorkforceService
from app.domains.identity.models import User

router = APIRouter(prefix="/workforce", tags=["Workforce, Shifts & Payroll"])


@router.post("/employees", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
async def create_employee(
    data: EmployeeCreate,
    current_user: User = Depends(require_permission("employee.manage")),
    db: AsyncSession = Depends(get_db),
):
    emp = await WorkforceService.create_employee(db, data)
    return EmployeeResponse.model_validate(emp)


@router.get("/employees", response_model=List[EmployeeResponse])
async def list_employees(
    branch_id: str,
    current_user: User = Depends(require_permission("employee.manage")),
    db: AsyncSession = Depends(get_db),
):
    employees = await WorkforceService.list_employees(db, branch_id)
    return [EmployeeResponse.model_validate(e) for e in employees]


@router.post("/attendance/clock-in", response_model=AttendanceResponse)
async def clock_in(
    data: ClockInRequest,
    current_user: User = Depends(require_permission("attendance.manage")),
    db: AsyncSession = Depends(get_db),
):
    att = await WorkforceService.clock_in(db, data)
    return AttendanceResponse.model_validate(att)


@router.post("/attendance/clock-out", response_model=AttendanceResponse)
async def clock_out(
    data: ClockOutRequest,
    current_user: User = Depends(require_permission("attendance.manage")),
    db: AsyncSession = Depends(get_db),
):
    att = await WorkforceService.clock_out(db, data)
    return AttendanceResponse.model_validate(att)


@router.post("/payroll/run", response_model=PayrollRunResponse, status_code=status.HTTP_201_CREATED)
async def run_monthly_payroll(
    data: RunPayrollRequest,
    current_user: User = Depends(require_permission("payroll.run")),
    db: AsyncSession = Depends(get_db),
):
    payroll = await WorkforceService.run_monthly_payroll(db, data)
    return PayrollRunResponse.model_validate(payroll)
