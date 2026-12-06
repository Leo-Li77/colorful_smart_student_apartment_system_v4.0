"""Student model: personal information plus the seven apartment applications.

Each application (term) has 4 statuses:
  0: Not in Progress (before start but not succeeded or failed)
  1: In Progress
  2: Processing Succeeded
  3: Processing Failed
"""

from typing import List


class StudentApartment:

    def __init__(
        self,
        name: str = "NAME",
        studentID: str = "000000000000",
        phoneNumber: str = "00000000000",
    ) -> None:
        # Use a list to simulate the dictionary (the index works as the key).
        # Every person has 8 slots: 7 applications plus the accommodation notice.
        self.iterms: List[int] = [0, 0, 0, 0, 0, 0, 0, 0]
        self.status: List[str] = [
            "<Not in Progress>",
            "<In Progress>",
            "<Processing Succeeded>",
            "<Processing Failed>",
        ]

        self.setName(name)
        self.setStudentID(studentID)
        self.setPhoneNumber(phoneNumber)

    # Setters and Getters
    def getName(self) -> str:
        return self.name

    def getStudentID(self) -> str:
        return self.studentID

    def getPhoneNumber(self) -> str:
        return self.phoneNumber

    def setName(self, name: str) -> None:
        self.name = name

    def setStudentID(self, studentID: str) -> None:
        self.studentID = studentID

    def setPhoneNumber(self, phoneNumber: str) -> None:
        self.phoneNumber = phoneNumber

    def cancelTerm(self, serialNumber: int) -> None:
        if self.iterms[serialNumber] == 1:
            self.iterms[serialNumber] = 3

    def applicationSuccess(self, serialNumber: int) -> None:
        if self.iterms[serialNumber] == 1:
            self.iterms[serialNumber] = 2

    def applicationFailed(self, serialNumber: int) -> None:
        if self.iterms[serialNumber] == 1:
            self.iterms[serialNumber] = 3

    def __str__(self) -> str:
        return (
            "\n{\n"
            "\033[92m<Name>                                   \033[0m" + self.name + "\n"
            "\033[92m<Student ID>                             \033[0m" + self.studentID + "\n"
            "\033[92m<Phone Number>                           \033[0m" + self.phoneNumber + "\n"
            "\033[92m<Iterms' Status>                         \033[0m" + "\n"
            "\033[92m  [Accommodation Application]            \033[0m" + self.status[self.iterms[0]] + "\n"
            "\033[92m  [Check-out Application]                \033[0m" + self.status[self.iterms[1]] + "\n"
            "\033[92m  [Accommodation Transfer Application]   \033[0m" + self.status[self.iterms[2]] + "\n"
            "\033[92m  [Apply Early]                          \033[0m" + self.status[self.iterms[3]] + "\n"
            "\033[92m  [Apply Late]                           \033[0m" + self.status[self.iterms[4]] + "\n"
            "\033[92m  [Item Borrowing Application]           \033[0m" + self.status[self.iterms[5]] + "\n"
            "\033[92m  [Activity Room Borrowing Application]  \033[0m" + self.status[self.iterms[6]] + "\n"
            "\033[92m  [Accommodation Notice]                 \033[0m" + self.status[self.iterms[7]] + "\n"
            "}"
        )
