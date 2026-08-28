from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, Date, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class Employee(Base):
    __tablename__ = "employees"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    department_id = Column(String(36), ForeignKey("departments.id", ondelete="SET NULL"), nullable=True, index=True)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    
    employee_code = Column(String(50), unique=True, nullable=False, index=True)  # E.g. EMP-101
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    phone = Column(String(30), nullable=False)
    email = Column(String(255), nullable=True)
    designation = Column(String(100), nullable=False)  # Head Chef, Sous Chef, Bartender, Waiter, Cashier
    base_monthly_salary = Column(Float, default=25000.0, nullable=False)
    hourly_rate = Column(Float, default=150.0, nullable=False)
    join_date = Column(Date, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    attendance_records = relationship("AttendanceRecord", back_populates="employee", cascade="all, delete-orphan", lazy="selectin")
    payslips = relationship("Payslip", back_populates="employee", cascade="all, delete-orphan", lazy="selectin")


class ShiftTemplate(Base):
    __tablename__ = "shift_templates"

    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)  # Morning Prep, Lunch Rush, Dinner Service
    start_time = Column(String(10), nullable=False)  # 09:00
    end_time = Column(String(10), nullable=False)  # 17:00
    break_minutes = Column(Integer, default=45, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)


class AttendanceRecord(Base):
    __tablename__ = "attendance_records"

    employee_id = Column(String(36), ForeignKey("employees.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    date = Column(Date, default=lambda: datetime.now(timezone.utc).date(), nullable=False, index=True)
    clock_in_time = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    clock_out_time = Column(DateTime(timezone=True), nullable=True)
    total_worked_hours = Column(Float, default=0.0, nullable=False)
    overtime_hours = Column(Float, default=0.0, nullable=False)
    status = Column(String(20), default="PRESENT", nullable=False)  # PRESENT, HALF_DAY, ABSENT, ON_LEAVE

    employee = relationship("Employee", back_populates="attendance_records", lazy="selectin")


class PayrollRun(Base):
    __tablename__ = "payroll_runs"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    month = Column(Integer, nullable=False)  # 1-12
    year = Column(Integer, nullable=False)  # 2026
    total_gross_pay = Column(Float, default=0.0, nullable=False)
    total_deductions = Column(Float, default=0.0, nullable=False)
    total_net_pay = Column(Float, default=0.0, nullable=False)
    status = Column(String(30), default="DRAFT", nullable=False)  # DRAFT, APPROVED, DISBURSED
    processed_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    payslips = relationship("Payslip", back_populates="payroll_run", cascade="all, delete-orphan", lazy="selectin")


class Payslip(Base):
    __tablename__ = "payslips"

    payroll_run_id = Column(String(36), ForeignKey("payroll_runs.id", ondelete="CASCADE"), nullable=False, index=True)
    employee_id = Column(String(36), ForeignKey("employees.id", ondelete="CASCADE"), nullable=False, index=True)
    base_salary = Column(Float, nullable=False)
    overtime_pay = Column(Float, default=0.0, nullable=False)
    allowances = Column(Float, default=0.0, nullable=False)
    statutory_deductions = Column(Float, default=0.0, nullable=False)  # PF, TDS
    net_salary = Column(Float, nullable=False)
    payment_status = Column(String(20), default="PENDING", nullable=False)  # PENDING, PAID

    payroll_run = relationship("PayrollRun", back_populates="payslips", lazy="selectin")
    employee = relationship("Employee", back_populates="payslips", lazy="selectin")
