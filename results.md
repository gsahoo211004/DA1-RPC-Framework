# Lab DA-1 Results

## Objective
Implement RPC framework with object marshalling and type validation.

## Method Implemented
calculate_grade_average(StudentProfile profile)

## Type Validation
validate_types() checks:
- name is string
- id is integer
- grades is list
- each grade is integer

Raises TypeError if incorrect data type is sent.

## Sample Output

Valid Input:
Server Response: 87.66

Invalid Input:
Server Response: TypeError: id must be an integer
