"""Validation rules for every piece of user input."""

from typing import List

from student.student_apartment import StudentApartment


class Validation:

    # Validation 1 : to judge whether a string can be converted to a long variable
    def judgeIsLong(self, value: str) -> bool:
        if not value:
            return False
        try:
            int(value)
        except ValueError:
            return False
        return True

    # Validation 2 : to judge whether a string can be converted to an int variable
    def judgeIsInt(self, value: str) -> bool:
        if not value:
            return False
        try:
            int(value)
        except ValueError:
            return False
        return True

    # Validation 3 : to judge whether the length of the variable match the length set
    def judgeLength(self, value: str, length: int) -> bool:
        return len(value) == length

    # Validation 4 : to judge whether the length of name (after removing the spaces) is longer than 2 characters
    def judgeName(self, name: str) -> bool:
        return len(name.strip()) >= 2

    # Validation 5 : to judge whether all the elements of studentID are number and whether studentID is consisted of 12 numbers
    def judgeID(self, studentID: str) -> bool:
        if len(studentID) != 12:
            return False
        try:
            int(studentID)
        except ValueError:
            return False
        return True

    # Validation 6 : to judge whether the studentID is already exist in studentStore
    def judgeUniqueID(self, studentID: str, store: List[StudentApartment]) -> bool:
        for student in store:
            if student.getStudentID() == studentID:
                return False
        return True

    # Validation 7 : to judge whether the phone number is exactly consisted of 11 elements and all of which are numbers
    def judgePhoneNumber(self, telephoneNumber: str) -> bool:
        if len(telephoneNumber) != 11:
            return False
        try:
            int(telephoneNumber)
        except ValueError:
            return False
        return True
