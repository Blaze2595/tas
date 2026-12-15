from typing import Optional
import datetime

from sqlalchemy import BigInteger, Column, Date, ForeignKeyConstraint, Identity, Integer, PrimaryKeyConstraint, SmallInteger, String, Table
from sqlalchemy.dialects.postgresql import BIT
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
import sqlalchemy.dialects.postgresql.bitstring

class Base(DeclarativeBase):
    pass


class Employee(Base):
    __tablename__ = 'employee'
    __table_args__ = (
        PrimaryKeyConstraint('employeeid', name='employee_pkey'),
    )

    employeeid: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    employeename: Mapped[str] = mapped_column(String(100), nullable=False)
    uniquename: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), nullable=False)
    isactive: Mapped[sqlalchemy.dialects.postgresql.bitstring.BitString] = mapped_column(BIT(1), nullable=False)
    title: Mapped[Optional[str]] = mapped_column(String(100))
    managername: Mapped[Optional[str]] = mapped_column(String(100))
    managerid: Mapped[Optional[str]] = mapped_column(String(100))
    locationid: Mapped[Optional[int]] = mapped_column(BigInteger)
    locationname: Mapped[Optional[str]] = mapped_column(String(100))
    countrycode: Mapped[Optional[str]] = mapped_column(String(20))
    countryname: Mapped[Optional[str]] = mapped_column(String(100))


t_location = Table(
    'location', Base.metadata,
    Column('locationname', String(150)),
    Column('country', String(50)),
    Column('active', BIT(1))
)


class Projects(Base):
    __tablename__ = 'projects'
    __table_args__ = (
        PrimaryKeyConstraint('projectid', name='projects_pkey'),
    )

    projectid: Mapped[int] = mapped_column(Integer, Identity(always=True, start=1, increment=1, minvalue=1, maxvalue=2147483647, cycle=False, cache=1), primary_key=True, autoincrement=True)
    projectcode: Mapped[Optional[str]] = mapped_column(String(200))
    projectname: Mapped[Optional[str]] = mapped_column(String(200))
    projecttype: Mapped[Optional[str]] = mapped_column(String(100))
    isactive: Mapped[Optional[sqlalchemy.dialects.postgresql.bitstring.BitString]] = mapped_column(BIT(1))
    projectmanager: Mapped[Optional[str]] = mapped_column(String(100))


class Proxyusers(Base):
    __tablename__ = 'proxyusers'
    __table_args__ = (
        PrimaryKeyConstraint('proxyuserid', name='proxyusers_pkey'),
    )

    proxyuserid: Mapped[int] = mapped_column(Integer, Identity(always=True, start=1, increment=1, minvalue=1, maxvalue=2147483647, cycle=False, cache=1), primary_key=True, autoincrement=True)
    assistantid: Mapped[str] = mapped_column(String(10), nullable=False)
    proxyforid: Mapped[str] = mapped_column(String(10), nullable=False)


class Relationtypes(Base):
    __tablename__ = 'relationtypes'
    __table_args__ = (
        PrimaryKeyConstraint('relationid', name='relationtypes_pkey'),
    )

    relationid: Mapped[int] = mapped_column(SmallInteger, Identity(always=True, start=1, increment=1, minvalue=1, maxvalue=32767, cycle=False, cache=1), primary_key=True, autoincrement=True)
    relationname: Mapped[str] = mapped_column(String(50), nullable=False)


class Requestmaildetails(Base):
    __tablename__ = 'requestmaildetails'
    __table_args__ = (
        PrimaryKeyConstraint('mailid', name='requestmaildetails_pkey'),
    )

    mailid: Mapped[int] = mapped_column(BigInteger, Identity(always=True, start=1, increment=1, minvalue=1, maxvalue=9223372036854775807, cycle=False, cache=1), primary_key=True, autoincrement=True)
    travelrequestid: Mapped[str] = mapped_column(String(50), nullable=False)
    statusid: Mapped[str] = mapped_column(String(50), nullable=False)
    fromname: Mapped[Optional[str]] = mapped_column(String(150))
    toname: Mapped[Optional[str]] = mapped_column(String(150))
    toemail: Mapped[Optional[str]] = mapped_column(String(500))
    subject: Mapped[Optional[str]] = mapped_column(String(500))
    ccname: Mapped[Optional[str]] = mapped_column(String(150))
    ccemail: Mapped[Optional[str]] = mapped_column(String(500))
    ismailsend: Mapped[Optional[sqlalchemy.dialects.postgresql.bitstring.BitString]] = mapped_column(BIT(1))
    lastupdateddate: Mapped[Optional[datetime.date]] = mapped_column(Date)
    retries: Mapped[Optional[int]] = mapped_column(Integer)


class Rolemaster(Base):
    __tablename__ = 'rolemaster'
    __table_args__ = (
        PrimaryKeyConstraint('rolesid', name='rolemaster_pkey'),
    )

    rolesid: Mapped[int] = mapped_column(Integer, Identity(always=True, start=1, increment=1, minvalue=1, maxvalue=2147483647, cycle=False, cache=1), primary_key=True, autoincrement=True)
    rolename: Mapped[str] = mapped_column(String(50), nullable=False)
    roledescription: Mapped[str] = mapped_column(String(500), nullable=False)


t_statusmaster = Table(
    'statusmaster', Base.metadata,
    Column('statusid', SmallInteger, nullable=False),
    Column('statuscode', String(10), nullable=False),
    Column('statusname', String(50), nullable=False)
)


class Travelrequestflow(Base):
    __tablename__ = 'travelrequestflow'
    __table_args__ = (
        PrimaryKeyConstraint('travelrequestflowid', name='travelrequestflow_pkey'),
    )

    travelrequestflowid: Mapped[int] = mapped_column(Integer, Identity(always=True, start=1, increment=1, minvalue=1, maxvalue=2147483647, cycle=False, cache=1), primary_key=True, autoincrement=True)
    travelrequestid: Mapped[int] = mapped_column(Integer, nullable=False)
    fromid: Mapped[int] = mapped_column(Integer, nullable=False)
    toid: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[int] = mapped_column(Integer, nullable=False)
    comments: Mapped[Optional[str]] = mapped_column(String(100))


class Travelrequestmaster(Base):
    __tablename__ = 'travelrequestmaster'
    __table_args__ = (
        PrimaryKeyConstraint('travelrequestid', name='travelrequestmaster_pkey'),
    )

    travelrequestid: Mapped[int] = mapped_column(Integer, Identity(always=True, start=1, increment=1, minvalue=1, maxvalue=2147483647, cycle=False, cache=1), primary_key=True, autoincrement=True)
    requesteddate: Mapped[datetime.date] = mapped_column(Date, nullable=False)
    employeeid: Mapped[str] = mapped_column(String(10), nullable=False)
    traveltype: Mapped[str] = mapped_column(String(1), nullable=False)
    accomadationrequired: Mapped[sqlalchemy.dialects.postgresql.bitstring.BitString] = mapped_column(BIT(1), nullable=False)
    ownarrangement: Mapped[sqlalchemy.dialects.postgresql.bitstring.BitString] = mapped_column(BIT(1), nullable=False)
    travelpurpose: Mapped[str] = mapped_column(String(500), nullable=False)
    assistantsid: Mapped[Optional[str]] = mapped_column(String(10))

    travelinfo: Mapped[list['Travelinfo']] = relationship('Travelinfo', back_populates='travelrequestmaster')


class Usercontactinfo(Base):
    __tablename__ = 'usercontactinfo'
    __table_args__ = (
        PrimaryKeyConstraint('id', name='usercontactinfo_pkey'),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True, start=1, increment=1, minvalue=1, maxvalue=9223372036854775807, cycle=False, cache=1), primary_key=True, autoincrement=True)
    empcd: Mapped[str] = mapped_column(String(10), nullable=False)
    contactname: Mapped[Optional[str]] = mapped_column(String(100))
    contactphone: Mapped[Optional[str]] = mapped_column(String(15))
    relationtypeid: Mapped[Optional[int]] = mapped_column(SmallInteger)
    relationdetails: Mapped[Optional[str]] = mapped_column(String(50))


class Users(Base):
    __tablename__ = 'users'
    __table_args__ = (
        PrimaryKeyConstraint('userid', name='users_pkey'),
    )

    userid: Mapped[int] = mapped_column(BigInteger, Identity(always=True, start=1, increment=1, minvalue=1, maxvalue=9223372036854775807, cycle=False, cache=1), primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(75), nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable=False)
    password: Mapped[str] = mapped_column(String(150), nullable=False)


class Visatype(Base):
    __tablename__ = 'visatype'
    __table_args__ = (
        PrimaryKeyConstraint('visatypeid', name='visatype_pkey'),
    )

    visatypeid: Mapped[int] = mapped_column(SmallInteger, Identity(always=True, start=1, increment=1, minvalue=1, maxvalue=32767, cycle=False, cache=1), primary_key=True, autoincrement=True)
    visatype: Mapped[Optional[str]] = mapped_column(String(20))


t_assistants = Table(
    'assistants', Base.metadata,
    Column('assistantid', String(10), nullable=False),
    Column('employeeid', BigInteger, nullable=False),
    Column('comments', String(500)),
    ForeignKeyConstraint(['employeeid'], ['employee.employeeid'], ondelete='CASCADE', name='assistants_employeeid_fkey')
)


class Travelinfo(Base):
    __tablename__ = 'travelinfo'
    __table_args__ = (
        ForeignKeyConstraint(['travelrequestid'], ['travelrequestmaster.travelrequestid'], ondelete='CASCADE', name='travelinfo_travelrequestid_fkey'),
        PrimaryKeyConstraint('travelinfoid', name='travelinfo_pkey')
    )

    travelinfoid: Mapped[int] = mapped_column(BigInteger, Identity(always=True, start=1, increment=1, minvalue=1, maxvalue=9223372036854775807, cycle=False, cache=1), primary_key=True, autoincrement=True)
    travelrequestid: Mapped[int] = mapped_column(Integer, nullable=False)
    onwardorigin: Mapped[str] = mapped_column(String(50), nullable=False)
    onwarddate: Mapped[datetime.date] = mapped_column(Date, nullable=False)
    onwarddestination: Mapped[str] = mapped_column(String(50), nullable=False)
    onwardtravelmode: Mapped[str] = mapped_column(String(10), nullable=False)
    returndate: Mapped[Optional[datetime.date]] = mapped_column(Date)
    returnorigin: Mapped[Optional[str]] = mapped_column(String(50))
    returndestination: Mapped[Optional[str]] = mapped_column(String(50))
    returntravelmode: Mapped[Optional[str]] = mapped_column(String(10))
    projectid: Mapped[Optional[str]] = mapped_column(String(50))
    projectduration: Mapped[Optional[str]] = mapped_column(String(10))
    passportnumber: Mapped[Optional[str]] = mapped_column(String(50))
    passportissuedate: Mapped[Optional[datetime.date]] = mapped_column(Date)
    passportexpirydate: Mapped[Optional[datetime.date]] = mapped_column(Date)
    visatypeid: Mapped[Optional[int]] = mapped_column(Integer)
    visanumber: Mapped[Optional[str]] = mapped_column(String(20))
    visaissuedate: Mapped[Optional[datetime.date]] = mapped_column(Date)
    visaexpirydate: Mapped[Optional[datetime.date]] = mapped_column(Date)
    travelbillable: Mapped[Optional[sqlalchemy.dialects.postgresql.bitstring.BitString]] = mapped_column(BIT(1))

    travelrequestmaster: Mapped['Travelrequestmaster'] = relationship('Travelrequestmaster', back_populates='travelinfo')
