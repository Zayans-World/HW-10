class Expression:
	def __init__(self, num1, num2, num3):
		self.num1 = num1
		self.num2 = num2
		self.num3 = num3

	def add_three(self):
		"""Calculate and print the addition of the three numbers."""
		result = self.num1 + self.num2 + self.num3
		print(f"The sum of {self.num1}, {self.num2} and {self.num3} is {result}")
		return result


if __name__ == "__main__":
	
	e1 = Expression(1, 2, 3)
	e1.add_three()

	e2 = Expression(10.5, 2.5, -3)
	e2.add_three()
