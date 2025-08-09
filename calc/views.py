from django.shortcuts import render, redirect
from django.http.response import HttpResponse
import datetime
from simpleeval import SimpleEval


# Create your views here.


class Expression:

    def __init__(self):
        self.data = ""
        self.calculator_history = []

        self.simple = SimpleEval()
        self.simple.functions = {}

    def calculate_expression(self):
        try:
            calculated_number = self.simple.eval(self.data)
        except:
            calculated_number = "Error"
        self.calculator_history.append(f"{self.data}={calculated_number}")
        self.data = str(calculated_number)

    def delete_expression(self):
        if self.data == "Error":
            self.data = ""
        self.data = self.data[:-1]

    def clear_input(self):
        self.data = ""

    def add_expression(self, expression: str):
        if self.data == "Error":
            self.data = expression
        else:
            self.data += expression


expression = Expression()


def index(request):
    global expression
    if request.method == "POST":
        numbers_symbols_clicked = request.POST.get("symbols-numbers")
        function_clicked = request.POST.get("function")

        if numbers_symbols_clicked:
            expression.add_expression(numbers_symbols_clicked)

        if function_clicked == "C":
            expression.clear_input()

        if function_clicked == "=":
            expression.calculate_expression()

        if function_clicked == "D":
            expression.delete_expression()

        if "history" in request.POST:
            return redirect("history")

    return render(
        request,
        template_name="index.html",
        context={
            "data": expression.data,
        }
    )


def show_history(request):
    global expression
    if request.method == "POST":
        if "back" in request.POST:
            return redirect("index")

    return render(
        request=request,
        template_name="History.html",
        context=
        {
            "history": expression.calculator_history,
        }
    )
