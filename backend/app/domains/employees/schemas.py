from datetime import date, datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr


# Employee
class EmployeeBase(BaseModel):
    employee_code: str
    first_name: str
    last_name: str
    phone: str
    email: Optional[EmailStr] = None
    designation: str
    base_monthly_salary: float = 25000.0
    hourly_rate: float = 150.0
    is_active: bool = True


class EmployeeCreate(EmployeeBase):
    organization_id: str
    branch_id: str
    department_id: Optional[str] = None


class EmployeeResponse(EmployeeBase):
    id: str
    organization_id: str
    branch_id: str
    department_id: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


# Attendance
class ClockInRequest(BaseModel):
    employee_id: str
    branch_id: str


class ClockOutRequest(BaseModel):
    attendance_id: str


class AttendanceResponse(BaseModel):
    id: str
    employee_id: str
    branch_id: str
    date: date
    clock_in_time: datetime
    clock_out_time: Optional[datetime] = None
    total_worked_hours: float
    overtime_hours: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


# Payroll
class RunPayrollRequest(BaseModel):
    organization_id: str
    branch_id: str
    month: int
    year: int


class PayslipResponse(BaseModel):
    id: str
    payroll_run_id: str
    employee_id: str
    base_salary: float
    overtime_pay: float
    allowances: float
    statutory_deductions: float
    net_salary: float
    payment_status: str
    created_at: datetime

    class Config:
        from_attributes = True


class PayrollRunResponse(BaseModel):
    id: str
    organization_id: str
    branch_id: str
    month: int
    year: int
    total_gross_pay: float
    total_deductions: float
    total_net_pay: float
    status: str
    payslips: List[PayslipResponse] = []
    processed_at: datetime
    created_at: datetime

    class Config:
        from_attributes = True
