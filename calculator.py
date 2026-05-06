#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Простой калькулятор на Python
"""

def add(x, y):
    """Сложение"""
    return x + y

def subtract(x, y):
    """Вычитание"""
    return x - y

def multiply(x, y):
    """Умножение"""
    return x * y

def divide(x, y):
    """Деление"""
    if y == 0:
        return "Ошибка: деление на ноль!"
    return x / y

def power(x, y):
    """Возведение в степень"""
    return x ** y

def modulo(x, y):
    """Остаток от деления"""
    if y == 0:
        return "Ошибка: деление на ноль!"
    return x % y

def calculator():
    """Главная функция калькулятора"""
    print("=" * 40)
    print("       Добро пожаловать в калькулятор!")
    print("=" * 40)
    
    while True:
        print("\nДоступные операции:")
        print("1. Сложение (+)")
        print("2. Вычитание (-)")
        print("3. Умножение (*)")
        print("4. Деление (/)")
        print("5. Возведение в степень (**)")
        print("6. Остаток от деления (%)")
        print("0. Выход")
        
        choice = input("\nВыберите операцию (0-6): ").strip()
        
        if choice == '0':
            print("\nСпасибо за использование калькулятора! До свидания!")
            break
        
        if choice not in ['1', '2', '3', '4', '5', '6']:
            print("Неверный выбор. Пожалуйста, выберите от 0 до 6.")
            continue
        
        try:
            num1 = float(input("Введите первое число: "))
            num2 = float(input("Введите второе число: "))
            
            if choice == '1':
                result = add(num1, num2)
                operation = "+"
            elif choice == '2':
                result = subtract(num1, num2)
                operation = "-"
            elif choice == '3':
                result = multiply(num1, num2)
                operation = "*"
            elif choice == '4':
                result = divide(num1, num2)
                operation = "/"
            elif choice == '5':
                result = power(num1, num2)
                operation = "**"
            elif choice == '6':
                result = modulo(num1, num2)
                operation = "%"
            
            print(f"\nРезультат: {num1} {operation} {num2} = {result}")
        
        except ValueError:
            print("Ошибка: введите корректное число!")
        except Exception as e:
            print(f"Произошла ошибка: {e}")

if __name__ == "__main__":
    calculator()
