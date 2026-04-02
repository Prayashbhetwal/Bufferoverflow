# Secure C Programming Fundamentals

## Overview
This project demonstrates secure coding practices in C, focusing on safe user 
input handling to prevent common vulnerabilities like buffer overflow and 
invalid input attacks.

## What the Program Does
- Accepts user input for name and age
- Displays a personalized greeting
- Calculates years remaining until the user turns 100

## Secure Coding Practices Applied
- **Buffer Overflow Prevention:** Used `fgets()` instead of `gets()` to limit input size
- **Input Validation:** Age is checked to ensure it is a positive integer within a valid range
- **Error Handling:** Invalid or unexpected inputs are caught and handled gracefully

## Files
- `secure_input.c` — Main C source code
- `report.pdf` — Analysis report on input validation and vulnerabilities

## Key Concepts
- C Programming
- Secure Coding
- Buffer Overflow Prevention
- Input Validation
- Cybersecurity Fundamentals

## Course
Introduction to Cybersecurity — Graduate Studies
