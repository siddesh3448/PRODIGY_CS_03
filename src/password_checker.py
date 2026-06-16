"""
Password Checker Module
=======================
This module provides utility functions to evaluate the complexity of a password.
It checks for length, presence of uppercase, lowercase, numeric, and special characters,
and detects repeating patterns to grade the password strength.
"""

import string

def check_length(password: str) -> int:
    """
    Returns the length of the password.
    
    Args:
        password (str): The password string to evaluate.
        
    Returns:
        int: Length of the password.
    """
    return len(password)

def check_uppercase(password: str) -> bool:
    """
    Checks if the password contains at least one uppercase letter.
    
    Args:
        password (str): The password string to evaluate.
        
    Returns:
        bool: True if at least one uppercase character is found, False otherwise.
    """
    return any(char.isupper() for char in password)

def check_lowercase(password: str) -> bool:
    """
    Checks if the password contains at least one lowercase letter.
    
    Args:
        password (str): The password string to evaluate.
        
    Returns:
        bool: True if at least one lowercase character is found, False otherwise.
    """
    return any(char.islower() for char in password)

def check_numbers(password: str) -> bool:
    """
    Checks if the password contains at least one numeric digit.
    
    Args:
        password (str): The password string to evaluate.
        
    Returns:
        bool: True if at least one digit is found, False otherwise.
    """
    return any(char.isdigit() for char in password)

def check_special(password: str) -> bool:
    """
    Checks if the password contains at least one special character.
    Special characters are defined as punctuation or non-alphanumeric non-space chars.
    
    Args:
        password (str): The password string to evaluate.
        
    Returns:
        bool: True if at least one special character is found, False otherwise.
    """
    special_set = set(string.punctuation)
    return any(char in special_set or (not char.isalnum() and not char.isspace()) for char in password)

def _has_repeating_patterns(password: str) -> bool:
    """
    Checks for obvious repeating patterns in the password.
    Returns True if repeating patterns are found, False otherwise.
    
    Patterns include:
    - 3 or more consecutive identical characters (e.g., 'aaa')
    - 3 or more character substrings that repeat (case-insensitive) (e.g., 'abc...abc')
    """
    # 1. Check for 3 or more consecutive identical characters
    for i in range(len(password) - 2):
        if password[i] == password[i+1] == password[i+2]:
            return True
            
    # 2. Check for repeated substrings of length 3 or more (case-insensitive)
    lower_password = password.lower()
    for length in range(3, len(lower_password) // 2 + 1):
        for i in range(len(lower_password) - 2 * length + 1):
            sub = lower_password[i:i+length]
            if lower_password.count(sub) > 1:
                return True
                
    return False

def calculate_strength(password: str) -> tuple[int, str]:
    """
    Calculates the password strength score (0-5) and classifies the password rating.
    
    Strength Criteria (Score out of 5):
    - 1 point: Length >= 8 characters
    - 1 point: Contains uppercase letter
    - 1 point: Contains lowercase letter
    - 1 point: Contains number
    - 1 point: Contains special character
    
    Classification Rules:
    - WEAK: Length < 8 OR missing multiple categories (less than 3 categories present)
    - MODERATE: Length >= 8 and at least 3 categories present
    - STRONG: Length >= 10 and all 4 categories present
    - VERY STRONG: Length >= 14, all 4 categories present, and no obvious repeating patterns
    
    Args:
        password (str): The password string to evaluate.
        
    Returns:
        tuple[int, str]: A tuple containing (strength_score, password_rating).
    """
    length = check_length(password)
    has_upper = check_uppercase(password)
    has_lower = check_lowercase(password)
    has_num = check_numbers(password)
    has_special = check_special(password)
    
    # Check number of categories present
    categories_present = sum([has_upper, has_lower, has_num, has_special])
    
    # Calculate score (out of 5)
    score = 0
    if length >= 8:
        score += 1
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_num:
        score += 1
    if has_special:
        score += 1
        
    # Classify password strength
    if length < 8 or categories_present < 3:
        rating = "WEAK"
    elif length >= 14 and categories_present == 4 and not _has_repeating_patterns(password):
        rating = "VERY STRONG"
    elif length >= 10 and categories_present == 4:
        rating = "STRONG"
    else:
        rating = "MODERATE"
        
    return score, rating

def generate_feedback(password: str, score: int, rating: str) -> list[str]:
    """
    Generates suggestions to improve the complexity of a password.
    
    Args:
        password (str): The password string.
        score (int): The current score.
        rating (str): The current rating.
        
    Returns:
        list[str]: A list of improvement suggestions.
    """
    suggestions = []
    length = check_length(password)
    has_upper = check_uppercase(password)
    has_lower = check_lowercase(password)
    has_num = check_numbers(password)
    has_special = check_special(password)
    
    # 1. Length Suggestions
    if length < 8:
        suggestions.append("Increase password length to at least 8 characters (ideally 14+ for maximum security).")
    elif length < 10 and rating in ["WEAK", "MODERATE"]:
        suggestions.append("Increase password length to 10 or more characters to target a STRONG rating.")
    elif length < 14 and rating == "STRONG":
        suggestions.append("Increase password length to 14 or more characters to qualify for VERY STRONG.")
        
    # 2. Uppercase Suggestions
    if not has_upper:
        suggestions.append("Add at least one uppercase letter (A-Z).")
        
    # 3. Lowercase Suggestions
    if not has_lower:
        suggestions.append("Add at least one lowercase letter (a-z).")
        
    # 4. Numbers Suggestions
    if not has_num:
        suggestions.append("Add at least one numeric digit (0-9).")
        
    # 5. Special Characters Suggestions
    if not has_special:
        suggestions.append("Add at least one special symbol (e.g., !, @, #, $, %, etc.).")
        
    # 6. Repeating patterns Suggestions
    if rating != "VERY STRONG" and length >= 14 and has_upper and has_lower and has_num and has_special:
        if _has_repeating_patterns(password):
            suggestions.append("Avoid repeating patterns (e.g., 'aaa'), sequential runs, or repeating groups (e.g., 'abc...abc').")
            
    return suggestions
