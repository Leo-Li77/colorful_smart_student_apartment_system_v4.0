"""Lookup helpers over the student store."""

from typing import List

from student.student_apartment import StudentApartment


class Functions:

    # Function 1 : to search a student in studentStore
    def searchStudentID(self, studentID: str, store: List[StudentApartment]) -> int:
        for index in range(len(store)):
            if store[index].getStudentID() == studentID.strip():
                return index
        return -1

    # Function 2 : to search all the objects with name same as the given one
    def searchStudentName(self, name: str, store: List[StudentApartment]) -> int:
        for index in range(len(store)):
            if store[index].getName() == name.strip():
                return index
        return -1
