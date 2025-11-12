// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract StudentRecord {

    // Structure to hold student data
    struct Student {
        uint id;
        string name;
        uint age;
        string course;
    }

    // Array to store students
    Student[] public students;

    // Event to log student addition
    event StudentAdded(uint id, string name);

    // Function to add a student
    function addStudent(uint _id, string memory _name, uint _age, string memory _course) public {
        students.push(Student(_id, _name, _age, _course));
        emit StudentAdded(_id, _name);
    }

    // Function to get student by index
    function getStudent(uint index) public view returns (uint, string memory, uint, string memory) {
        require(index < students.length, "Invalid index");
        Student memory s = students[index];
        return (s.id, s.name, s.age, s.course);
    }

    // Function to get total number of students
    function getStudentCount() public view returns (uint) {
        return students.length;
    }

    // Fallback function (triggered when contract receives Ether or invalid call)
    fallback() external payable {
        // Simply accept Ether and log event
        emit Received(msg.sender, msg.value, "Fallback triggered");
    }

    // Receive function (for plain Ether transfers)
    receive() external payable {
        emit Received(msg.sender, msg.value, "Receive triggered");
    }

    // Event for fallback/receive
    event Received(address sender, uint amount, string message);
}


