// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Bank {
    mapping(address => uint) private balances;

    // Constructor can accept Ether during deployment (optional)
    constructor() payable {
        if (msg.value > 0) {
            balances[msg.sender] = msg.value;
        }
    }

    // Deposit function (must be payable)
    function deposit() public payable {
        require(msg.value > 1, "Deposit amount must be greater than zero");
        balances[msg.sender] += msg.value;
    }

    // Withdraw function
    function withdraw(uint _amount) public {
        require(_amount > 0, "Withdraw amount must be greater than zero");
        require(balances[msg.sender] >= _amount, "Insufficient balance");

        balances[msg.sender] -= _amount;
        payable(msg.sender).transfer(_amount);
    }

    // Show balance of the sender
    function getBalance() public view returns (uint) {
        return balances[msg.sender];
    }
}

