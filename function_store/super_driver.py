"""Base driver holding the student store and every menu operation."""

import json
import sys
import webbrowser
from pathlib import Path
from typing import List, Optional

from function_store.color_store import ColorStore
from function_store.functions import Functions
from student.student_apartment import StudentApartment
from validations.validation import Validation

DATA_FILE = "students.json"


class SuperDriver:

    def __init__(self) -> None:
        # Fields
        self.studentStore: List[StudentApartment] = []

        # Create the helper objects whose methods are used below
        self.validation = Validation()
        self.functions = Functions()
        self.colorStore = ColorStore()

    # The option 1 : Add New Student and Start Project
    def addAndStart(self) -> None:

        print(self.colorStore.yellow("\n---------------"))
        print(self.colorStore.yellow(" Start Project "))
        print(self.colorStore.yellow("---------------"))

        # input and validate the name
        name = input(self.colorStore.yellow("[Enter name]         "))
        while not self.validation.judgeName(name):
            name = input(self.colorStore.red("[Please enter a name longer than 2 words] "))

        # input and validate studentID
        studentIDForTest = input(self.colorStore.yellow("[Enter student ID]   "))
        while (
            not self.validation.judgeID(studentIDForTest)
            or not self.validation.judgeUniqueID(studentIDForTest, self.studentStore)
            or not self.validation.judgeIsLong(studentIDForTest)
        ):
            if not self.validation.judgeUniqueID(studentIDForTest, self.studentStore):
                studentIDForTest = input(self.colorStore.red("[Please enter an ID not registered] "))
            elif not self.validation.judgeIsLong(studentIDForTest):
                studentIDForTest = input(self.colorStore.red("[Please enter an ID consists of integers] "))
            else:
                studentIDForTest = input(self.colorStore.red("[Please enter an ID with exactly 12 digits] "))
        studentID = studentIDForTest

        # input and validate phone number
        phoneNumber = input(self.colorStore.yellow("[Enter phone number] "))
        while not self.validation.judgePhoneNumber(phoneNumber):
            phoneNumber = input(self.colorStore.red("[Please enter a valid phone number] "))

        newStudent = StudentApartment(name, studentID, phoneNumber)
        self.studentStore.append(newStudent)

        print(self.colorStore.yellow(
            "\n-------------------------\n"
            " Choose Project to Start\n"
            "-------------------------\n"
            "1) Accommodation Application\n"
            "2) Check-out Application\n"
            "3) Accommodation Transfer Application\n"
            "4) Apply Early\n"
            "5) Apply Late\n"
            "6) Item Borrowing Application\n"
            "7) Activity Room Borrowing Application\n"
        ), end="")

        startProjectNumber = 1
        startProjectNumberForTest = input(self.colorStore.yellow("[Enter your project number to start] "))
        while True:

            if not self.validation.judgeIsInt(startProjectNumberForTest):
                startProjectNumberForTest = input(self.colorStore.red("[Please enter an integer number] "))
                continue

            startProjectNumber = int(startProjectNumberForTest)

            if startProjectNumber < 1 or startProjectNumber > 7:
                startProjectNumberForTest = input(self.colorStore.red("[Please enter a number between 1 and 7] "))
                continue

            break

        flag1 = False
        for i in range(len(self.studentStore)):
            if self.studentStore[i].getStudentID() == studentID:
                self.studentStore[i].iterms[startProjectNumber - 1] = 1
                flag1 = True
                break
        if not flag1:
            print(self.colorStore.red("<Please enter a valid student ID!>"))

    # The option 2 : Start Project
    def startProject(self) -> None:

        print(self.colorStore.green("\n---------------"))
        print(self.colorStore.green(" Start Project "))
        print(self.colorStore.green("---------------"))

        if not self.studentStore:
            print(self.colorStore.red("<Before you choose other option, you should add a student at first.>"))
        else:
            studentID = input(self.colorStore.green("[Enter student ID to start project] "))
            while not self.validation.judgeID(studentID) or not self.validation.judgeIsLong(studentID):
                studentID = input(self.colorStore.red("[Please enter a valid student ID] "))

            print(self.colorStore.green(
                "\n-------------------------\n"
                " Choose Project to Start\n"
                "-------------------------\n"
                "1) Accommodation Application\n"
                "2) Check-out Application\n"
                "3) Accommodation Transfer Application\n"
                "4) Apply Early\n"
                "5) Apply Late\n"
                "6) Item Borrowing Application\n"
                "7) Activity Room Borrowing Application\n"
            ), end="")

            option = 1
            optionForTest = input(self.colorStore.green("[Enter your project number] "))
            while True:

                if not self.validation.judgeIsInt(optionForTest):
                    optionForTest = input(self.colorStore.red("[Please enter an integer option] "))
                    continue

                option = int(optionForTest)

                if option < 1 or option > 7:
                    optionForTest = input(self.colorStore.red("[Please enter an option between 1 and 7] "))
                    continue

                break

            flag = False
            for i in range(len(self.studentStore)):
                if self.studentStore[i].getStudentID() == studentID:
                    self.studentStore[i].iterms[option - 1] = 1
                    flag = True
                    break
            if not flag:
                print(self.colorStore.red("<You have not been added to the student list yet!>"))

    # The option 3 : Update Project Status
    def updateStatus(self) -> None:

        print(self.colorStore.purple("\n---------------"))
        print(self.colorStore.purple(" Update Status "))
        print(self.colorStore.purple("---------------"))

        if not self.studentStore:
            print(self.colorStore.red("<Before you choose other option, you should add a student at first.>"))
        else:
            studentID = input(self.colorStore.purple("[Enter your studentID] "))
            while not self.validation.judgeID(studentID) or not self.validation.judgeIsLong(studentID):
                studentID = input(self.colorStore.red("[Please enter a valid student ID] "))

            print(self.colorStore.purple(
                "\n--------------------------\n"
                " Choose Project to Update\n"
                "--------------------------\n"
                "1) Accommodation Application\n"
                "2) Check-out Application\n"
                "3) Accommodation Transfer Application\n"
                "4) Apply Early\n"
                "5) Apply Late\n"
                "6) Item Borrowing Application\n"
                "7) Activity Room Borrowing Application\n"
            ), end="")

            itermNumber = 1
            itermNumberForTest = input(self.colorStore.purple("[Enter your project number to update] "))
            while True:

                if not self.validation.judgeIsInt(itermNumberForTest):
                    itermNumberForTest = input(self.colorStore.red("[Please enter an integer number] "))
                    continue

                itermNumber = int(itermNumberForTest)

                if itermNumber < 1 or itermNumber > 7:
                    itermNumberForTest = input(self.colorStore.red("[Please enter a number between 1 and 7] "))
                    continue

                break

            print(self.colorStore.purple(
                "\n----------------\n"
                " Update Options\n"
                "----------------\n"
                "1) Cancel the Application\n"
                "2) Application Succeeded\n"
                "3) Application Failed\n"
            ), end="")

            option = 1
            optionForTest = input(self.colorStore.purple("[Enter your option to update] "))
            while True:

                if not self.validation.judgeIsInt(optionForTest.strip()):
                    optionForTest = input(self.colorStore.red("[Please enter an integer option] "))
                    continue

                option = int(optionForTest.strip())

                if option < 1 or option > 3:
                    optionForTest = input(self.colorStore.red("[Please enter a number between 1 and 3] "))
                    continue

                break

            flag = False
            for i in range(len(self.studentStore)):
                if self.studentStore[i].getStudentID() == studentID:
                    if option == 1:
                        self.studentStore[i].cancelTerm(itermNumber - 1)
                        flag = True
                    elif option == 2:
                        self.studentStore[i].applicationSuccess(itermNumber - 1)
                        flag = True
                    elif option == 3:
                        self.studentStore[i].applicationFailed(itermNumber - 1)
                        flag = True
                    else:
                        print(self.colorStore.red("<Please enter a valid option!>"))
                    break
            if not flag:
                print(self.colorStore.red("<Please enter a valid project number!>"))

    # The option 4 : Display Your Projects
    def displayPersonalProject(self) -> None:

        print(self.colorStore.cyan("\n---------------------------"))
        print(self.colorStore.cyan(" Display Personal Projects "))
        print(self.colorStore.cyan("---------------------------"))
        if not self.studentStore:
            print(self.colorStore.red("<Before you choose other option, you should add a student at first.>"))
        else:
            studentID = input(self.colorStore.cyan("[Enter your studentID] ")).strip()
            while len(studentID) != 12 or not self.validation.judgeID(studentID):
                studentID = input(self.colorStore.red("[Please enter a valid student ID] ")).strip()

            flag = False
            for i in range(len(self.studentStore)):
                if self.studentStore[i].getStudentID() == studentID:
                    print(self.studentStore[i])
                    flag = True
                    break
            if not flag:
                print(self.colorStore.red("<Student ID does not exist!>"))

    # The option 5 : Display Everyone's Projects
    def displayAllProjects(self) -> None:

        print(self.colorStore.brightBlue("\n----------------------"))
        print(self.colorStore.brightBlue(" Display All Projects "))
        print(self.colorStore.brightBlue("----------------------"))
        if not self.studentStore:
            print(self.colorStore.red("<Before you choose other option, you should add a student at first.>"))
        else:
            for student in self.studentStore:
                print(student)

    # The option 6 : Accommodation Notice
    def accommodationNotice(self) -> None:

        resourcePath = Path(__file__).resolve().parent.parent / "files" / "accommodation_notice.html"

        try:
            if not resourcePath.is_file():
                print(
                    "\033[91mHTML resource not found: " + str(resourcePath) + "\033[0m",
                    file=sys.stderr,
                )
                return

            # Automatically open the page in the default browser
            if webbrowser.open(resourcePath.as_uri()):
                print("\033[96mDormitory agreement opened in browser.\033[0m")
            else:
                print("\033[93mCannot open browser. File location: " + str(resourcePath) + "\033[0m")

        except OSError as e:
            print("\033[91mFailed to open dormitory agreement: " + str(e) + "\033[0m", file=sys.stderr)

    # The option 7 : (To Sort in Ascending Order by StudentID)
    def sortStudentID(self) -> None:

        print(self.colorStore.brightBlue("\n------------------------------------------------"))
        print(self.colorStore.brightBlue(" Sort StudentsID and Display Everyone's Projects "))
        print(self.colorStore.brightBlue("-------------------------------------------------"))

        if not self.studentStore:
            print(self.colorStore.red("<Before you choose other option, you should add a student at first.>"))
        else:
            for i in range(len(self.studentStore) - 1):
                min_index = i
                for j in range(i + 1, len(self.studentStore)):
                    if int(self.studentStore[j].getStudentID()) < int(
                        self.studentStore[min_index].getStudentID()
                    ):
                        min_index = j
                if min_index != i:
                    self.studentStore[min_index], self.studentStore[i] = (
                        self.studentStore[i],
                        self.studentStore[min_index],
                    )
            self.displayAllProjects()

    # The option 8 : Delete Student from List
    def deleteStudent(self) -> None:

        print(self.colorStore.purple("\n----------------"))
        print(self.colorStore.purple(" Delete Student "))
        print(self.colorStore.purple("----------------"))

        if not self.studentStore:
            print(self.colorStore.red("<Before you choose other option, you should add a student at first.>"))
        else:
            studentID = input(self.colorStore.purple("[Enter studentID to delete] "))
            while not self.validation.judgeID(studentID):
                studentID = input(self.colorStore.red("[Please enter a valid student ID] "))

            flag = False
            # Traverse backwards so that removing an item does not skip its neighbours
            for i in range(len(self.studentStore) - 1, -1, -1):
                if self.studentStore[i].getStudentID() == studentID:
                    self.studentStore.pop(i)
                    flag = True
            if not flag:
                print(self.colorStore.red("<Student Not Found!>"))

    # The option 9
    def searchStudentWithName(self) -> None:

        print(self.colorStore.cyan("\n--------------------------"))
        print(self.colorStore.cyan(" Search Student with Name "))
        print(self.colorStore.cyan("--------------------------"))

        if not self.studentStore:
            print(self.colorStore.red("<Before you choose other option, you should add a student at first.>"))
        else:

            name = input(self.colorStore.cyan("[Enter a name to search] ")).strip()

            flag = False
            for student in self.studentStore:
                if student.getName() == name:
                    print(student)
                    flag = True
            if not flag:
                print(self.colorStore.cyan("<Name does not exist!>"))

    # The option 10 : Save Data to File
    def saveData(self) -> None:

        print(self.colorStore.green("\n-------------"))
        print(self.colorStore.green(" Save Data "))
        print(self.colorStore.green("-------------"))

        records = [
            {
                "name": student.getName(),
                "studentID": student.getStudentID(),
                "phoneNumber": student.getPhoneNumber(),
                "iterms": student.iterms,
            }
            for student in self.studentStore
        ]

        try:
            with open(DATA_FILE, "w", encoding="utf-8") as file:
                json.dump(records, file, ensure_ascii=False, indent=2)
        except OSError as e:
            print(self.colorStore.red("<Failed to save data: " + str(e) + ">"))
            return

        print(self.colorStore.green(
            "<" + str(len(records)) + " student(s) saved to " + DATA_FILE + ">"
        ))

    # The option 11 : Load Data from File
    def loadData(self) -> None:

        print(self.colorStore.cyan("\n-------------"))
        print(self.colorStore.cyan(" Load Data "))
        print(self.colorStore.cyan("-------------"))

        if not Path(DATA_FILE).is_file():
            print(self.colorStore.red("<Data file not found: " + DATA_FILE + ">"))
            return

        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                records = json.load(file)
        except (OSError, json.JSONDecodeError) as e:
            print(self.colorStore.red("<Failed to load data: " + str(e) + ">"))
            return

        if not isinstance(records, list):
            print(self.colorStore.red("<Data file is not a valid student list.>"))
            return

        loaded: List[StudentApartment] = []
        for record in records:
            student = self._toStudent(record)
            if student is None:
                print(self.colorStore.red("<Invalid record in data file, nothing loaded.>"))
                return
            loaded.append(student)

        self.studentStore = loaded
        print(self.colorStore.cyan(
            "<" + str(len(loaded)) + " student(s) loaded from " + DATA_FILE + ">"
        ))

    def _toStudent(self, record: object) -> Optional[StudentApartment]:
        if not isinstance(record, dict):
            return None

        name = record.get("name")
        studentID = record.get("studentID")
        phoneNumber = record.get("phoneNumber")
        iterms = record.get("iterms", [0, 0, 0, 0, 0, 0, 0, 0])

        if not all(isinstance(value, str) for value in (name, studentID, phoneNumber)):
            return None
        if (
            not isinstance(iterms, list)
            or len(iterms) != 8
            or not all(
                isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 3
                for value in iterms
            )
        ):
            return None

        student = StudentApartment(name, studentID, phoneNumber)
        student.iterms = list(iterms)
        return student
