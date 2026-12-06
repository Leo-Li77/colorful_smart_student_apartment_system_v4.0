"""Program entry point: banner, menu loop, and option dispatch."""

from function_store.super_driver import SuperDriver


class Driver(SuperDriver):

    # The constructor of Driver Class
    def __init__(self) -> None:
        super().__init__()
        self.runMenu()

    # Show the menu and get option from user.
    def getOption(self) -> int:

        print(self.colorStore.blue(
            "\n\n\n--------------------\n"
            " Operation Choosing\n"
            "--------------------\n"
            "0) Exit\n"
            "1) Add New Student and Start Project\n"
            "2) Start Project\n"
            "3) Update Project Status\n"
            "4) Display Your Projects\n"
            "5) Display Everyone's Projects\n"
            "6) Accommodation Agreement\n"
            "7) Sort StudentsID and Display Everyone's Projects\n"
            "8) Delete Student from List\n"
            "9) Search Student with Name\n"
            "10) Save Data to File\n"
            "11) Load Data from File\n"
        ), end="")

        option = 1
        optionForTest = input(self.colorStore.blue("[Enter option to handle] "))
        while True:

            if not self.validation.judgeIsInt(optionForTest):
                optionForTest = input(self.colorStore.red("[Please enter a integer option] "))
                continue

            option = int(optionForTest)

            if option < 0 or option > 11:
                optionForTest = input(self.colorStore.red("[Please enter an option between 0 and 11] "))
                continue

            break

        return option

    # Run methods depends on what option you get from your user.
    def runMenu(self) -> None:

        option = self.getOption()
        if option == 0:
            print(self.colorStore.blue("\n\nExiting Program...\n"))
        while option != 0:
            match option:
                case 1:
                    self.addAndStart()
                case 2:
                    self.startProject()
                case 3:
                    self.updateStatus()
                case 4:
                    self.displayPersonalProject()
                case 5:
                    self.displayAllProjects()
                case 6:
                    self.accommodationNotice()
                case 7:
                    self.sortStudentID()
                case 8:
                    self.deleteStudent()
                case 9:
                    self.searchStudentWithName()
                case 10:
                    self.saveData()
                case 11:
                    self.loadData()
            option = self.getOption()


def main() -> None:
    print("--------------------------------------")
    print(" Student Apartment System-Version 4.0 ")
    print("--------------------------------------\n")

    Driver()

    print("Byebye! Thank you for using Student Apartment System-Version 4.0\n")


if __name__ == "__main__":
    main()
