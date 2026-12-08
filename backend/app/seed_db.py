from sqlalchemy import select

from .database import SessionLocal
from .models import Course, AcademicYear, Module, Student


# Academic programme reference:
# https://nci.akarisoftware.com/index.cfm/page/course/courseId/9688/prgdeliveryperiodid/1022

# Module names based on the NCI Computing programme.
# Module codes are internal prototype identifiers.
# Year 4 represents the Software Development specialisation.
MODULE_DATA = {
    1: [
        #Semester 1
        ("DM", "Discrete Mathematics"),
        ("IDSAI", "Introduction to Data Science & AI"),
        ("CT", "Computational Thinking"),
        ("PC", "Programming Concepts"),
        ("WDD", "Web Design & Development"),

        #Semester 2
        ("CA", "Computer Architecture"),
        ("OS", "Operating Systems"),
        ("IDMD", "Introduction to Data Modelling & Databases"),
        ("CI", "The Computing Industry"),
        ("IP", "Introduction to Programming")
    ],
    2: [
        #Semester 1
        ("DCN", "Data Communications & Networking"),
        ("ADB", "Advanced Databases"),
        ("DP", "Data Programming"),
        ("OOP", "Object Oriented Programming"),
        ("WAD", "Web Application Development"),

        #Semester 2
        ("IBE", "Innovation & Business Entrepreneurship"),
        ("SWE", "Software Engineering"),
        ("SQT", "Software Quality & Testing"),
        ("TP", "Team Project"),
        ("DSA", "Data Structures & Algorithms")
    ],
    3: [
        #Semester 1 - Common modules
        ("SFD", "Security Fundamentals & Development"),
        ("ACN", "Advanced Computer Networks"),

        #Semester 1 - Technical electives
        ("AI", "Artificial Intelligence"),
        ("AP", "Advanced Programming"),

        #Semester 2 - Shared internship discussion space
        ("INT", "Internship")
    ],
    4: [
        #Year-long module
        ("FYP", "Final Year Project"),

        #Semester 1
        ("GESS", "Governance, Ethics, Security & Sustainability"),
        ("CAD", "Cloud Application Development"),
        ("SAP", "Secure Application Programming"),

        #Semester 2
        ("IOT", "IoT Fundamentals & Development"),
        ("DOS", "DevOpsSec"),
        ("BC", "Blockchain")
    ]
}


def seed_db():
    #Open a database session and transaction.
    with SessionLocal.begin() as db:

        #Find or create the demonstration course.
        course = db.scalar(
            select(Course).where(
                Course.code == "BSHC-DEMO"
            )
        )

        if course is None:
            course = Course(
                code="BSHC-DEMO",
                name="BSc (Hons) Computing"
            )
            db.add(course)
            db.flush()

        academic_years = {}

        #Create academic years and modules.
        for year_number, modules in MODULE_DATA.items():

            year = db.scalar(
                select(AcademicYear).where(
                    AcademicYear.course_id == course.id,
                    AcademicYear.year_number == year_number
                )
            )

            if year is None:
                year = AcademicYear(
                    course_id=course.id,
                    year_number=year_number
                )
                db.add(year)
                db.flush()

            academic_years[year_number] = year.id

            for code, name in modules:

                module = db.scalar(
                    select(Module).where(
                        Module.academic_year_id == year.id,
                        Module.code == code
                    )
                )

                if module is None:
                    db.add(
                        Module(
                            academic_year_id=year.id,
                            code=code,
                            name=name
                        )
                    )

        #Create synthetic student profiles.
        students = [
            ("Demo Student One", "student1@example.com", 1),
            ("Demo Student Two", "student2@example.com", 4)
        ]

        for name, email, year_number in students:

            student = db.scalar(
                select(Student).where(
                    Student.email == email
                )
            )

            if student is None:
                db.add(
                    Student(
                        academic_year_id=academic_years[year_number],
                        display_name=name,
                        email=email
                    )
                )

    print("Database seeding completed successfully.")


if __name__ == "__main__":
    seed_db()