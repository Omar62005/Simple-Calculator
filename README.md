# Simple Calculator

A command-line calculator application built in Python that performs basic arithmetic operations with user-friendly input validation and error handling.

## Features

- **Basic Arithmetic Operations**: Addition, subtraction, multiplication, and division
- **Input Validation**: Handles invalid number inputs gracefully
- **Error Handling**: Prevents division by zero with appropriate error messages
- **Continuous Operation**: Allows multiple calculations in a single session
- **User-Friendly Interface**: Clear prompts and formatted output

## Requirements

- Python 3.10 or higher (uses `match` statement)
- No external dependencies required

## Installation

1. Clone or download the calculator script
2. Ensure Python 3.10+ is installed on your system
3. No additional installation steps required

## Usage

### Running the Calculator

```bash
python calculator.py
```

### How to Use

1. **Start the Program**: Run the script to see the welcome message
2. **Enter Numbers**: Input your first and second numbers when prompted
3. **Choose Operation**: Select from the available operations:
   - `+` for addition
   - `-` for subtraction
   - `*` for multiplication
   - `/` for division
4. **View Result**: The calculator displays the result
5. **Continue or Exit**: Choose whether to perform another calculation

### Example Session

```
======= Welcome ========
========================
Please Enter First Number : 10
Please Enter Second Number : 5
Operations available are : + , - , * , /
Please Choose operation : +
Total is = 15.0

Do you want to continue? (y/n): y
Please Enter First Number : 20
Please Enter Second Number : 4
Operations available are : + , - , * , /
Please Choose operation : /
5.0

Do you want to continue? (y/n): n
Thank you for using the calculator. Goodbye!
```

## Code Structure

### Functions

- **`addition(num1, num2)`**: Performs addition and returns formatted result
- **`subtraction(num1, num2)`**: Performs subtraction and returns formatted result
- **`multiply(num1, num2)`**: Performs multiplication and returns formatted result
- **`divide(num1, num2)`**: Performs division with zero-division error handling
- **`logic()`**: Handles user input, operation selection, and calculation execution
- **`main()`**: Controls the main program loop and continuation logic

### Error Handling

- **Invalid Number Input**: Prompts user to re-enter valid numbers
- **Division by Zero**: Returns error message instead of crashing
- **Invalid Operations**: Notifies user of unsupported operations
- **Invalid Continue Choice**: Prompts for valid y/n input

## Features Explained

### Input Validation
The calculator uses try-except blocks to catch `ValueError` exceptions when converting user input to float, ensuring the program doesn't crash on invalid input.

### Division Safety
The division function includes error handling for division by zero, preventing runtime errors and providing user-friendly feedback.

### Continuous Operation
The main loop allows users to perform multiple calculations without restarting the program, with a clear exit mechanism.

## Potential Improvements

- Add support for more advanced operations (exponentiation, square root, etc.)
- Implement calculation history
- Add support for expressions (e.g., "2 + 3 * 4")
- Create a graphical user interface (GUI)

## Contributing

Feel free to fork this project and submit pull requests for improvements or bug fixes.
