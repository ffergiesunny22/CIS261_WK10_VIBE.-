# Faith Ferguson
# CIS261
# WK10 VIBE Coding

import os
import sys

def getch():
	"""Read a single character from stdin without echo. Cross-platform."""
	try:
		# Windows
		import msvcrt
		ch = msvcrt.getch()
		try:
			return ch.decode()
		except Exception:
			return ch
	except ImportError:
		# Unix
		import tty
		import termios
		fd = sys.stdin.fileno()
		old = termios.tcgetattr(fd)
		try:
			tty.setraw(fd)
			ch = sys.stdin.read(1)
		finally:
			termios.tcsetattr(fd, termios.TCSADRAIN, old)
		return ch


class Student:
	def __init__(self, name, sid, test1, test2, test3):
		self.name = name
		self.id = sid
		self.test1 = float(test1)
		self.test2 = float(test2)
		self.test3 = float(test3)
		self.average = 0.0
		self.grade = ''
		self.compute_grade()

	def compute_grade(self):
		self.average = round((self.test1 + self.test2 + self.test3) / 3.0, 2)
		if 90 <= self.average <= 100:
			self.grade = 'A'
		elif 80 <= self.average < 90:
			self.grade = 'B'
		elif 70 <= self.average < 80:
			self.grade = 'C'
		elif 60 <= self.average < 70:
			self.grade = 'D'
		else:
			self.grade = 'F'

	def to_record(self):
		return f"{self.name}|{self.id}|{self.test1:.2f}|{self.test2:.2f}|{self.test3:.2f}|{self.average:.2f}|{self.grade}"


FILENAME = 'student_grades.txt'


def load_records():
	students = []
	if not os.path.exists(FILENAME):
		return students
	try:
		with open(FILENAME, 'r', encoding='utf-8') as f:
			for line in f:
				line = line.strip()
				if not line:
					continue
				parts = line.split('|')
				if len(parts) < 7:
					continue
				name, sid, t1, t2, t3, avg, grade = parts[:7]
				try:
					s = Student(name, sid, float(t1), float(t2), float(t3))
					# override computed average/grade with file values to preserve exact formatting
					s.average = float(avg)
					s.grade = grade
					students.append(s)
				except Exception:
					continue
	except Exception as e:
		print(f"Error loading records: {e}")
	return students


def save_records(students):
	try:
		with open(FILENAME, 'w', encoding='utf-8') as f:
			for s in students:
				f.write(s.to_record() + '\n')
		print(f"Saved {len(students)} record(s) to {FILENAME}.")
	except Exception as e:
		print(f"Error saving records: {e}")


def add_student(students):
	print('\nAdd New Student (press ESC at any prompt to cancel)')
	try:
		name = input('Student name: ').strip()
		if name == '' or name == '\x1b':
			print('Cancelled adding student.')
			return
		sid = input('Student ID: ').strip()
		if sid == '' or sid == '\x1b':
			print('Cancelled adding student.')
			return
		def get_score(prompt):
			while True:
				val = input(prompt).strip()
				if val == '\x1b':
					raise KeyboardInterrupt
				try:
					f = float(val)
					if f < 0 or f > 100:
						print('Enter a value between 0 and 100.')
						continue
					return f
				except ValueError:
					print('Invalid number. Try again.')

		t1 = get_score('Test 1 score: ')
		t2 = get_score('Test 2 score: ')
		t3 = get_score('Test 3 score: ')
		s = Student(name, sid, t1, t2, t3)
		students.append(s)
		print(f"Added student {name} with average {s.average:.2f} and grade {s.grade}.")
	except KeyboardInterrupt:
		print('Add student cancelled.')


def display_students(students):
	if not students:
		print('\nNo student records to display.')
		return
	print('\nStudents:')
	hdr = f"{'Name':20} | {'ID':10} | {'T1':6} | {'T2':6} | {'T3':6} | {'Avg':6} | {'Grade':5}"
	print(hdr)
	print('-' * len(hdr))
	for s in students:
		print(f"{s.name:20} | {s.id:10} | {s.test1:6.2f} | {s.test2:6.2f} | {s.test3:6.2f} | {s.average:6.2f} | {s.grade:5}")


def class_statistics(students):
	if not students:
		print('\nNo records for statistics.')
		return
	averages = [s.average for s in students]
	highest = max(averages)
	lowest = min(averages)
	class_avg = round(sum(averages) / len(averages), 2)
	top_students = [s for s in students if s.average == highest]
	low_students = [s for s in students if s.average == lowest]
	print('\nClass Statistics:')
	print(f"Highest average: {highest:.2f} (" + ', '.join([t.name for t in top_students]) + ")")
	print(f"Lowest average: {lowest:.2f} (" + ', '.join([t.name for t in low_students]) + ")")
	print(f"Class average: {class_avg:.2f}")


def search_student(students):
	if not students:
		print('\nNo records to search.')
		return
	name = input('\nEnter name to search (case-insensitive): ').strip().lower()
	if not name:
		print('Empty search.')
		return
	found = [s for s in students if name in s.name.lower()]
	if not found:
		print('No matching students found.')
		return
	print(f"Found {len(found)} match(es):")
	for s in found:
		print(f"- {s.name} ({s.id}): Avg {s.average:.2f}, Grade {s.grade}")


def main():
	students = load_records()
	print('Student Grade Calculator')
	while True:
		print('\nMain Menu:')
		print('1) Add new student')
		print('2) Display all students')
		print('3) Class statistics')
		print('4) Search student by name')
		print('5) Save records')
		print('6) Load records from file')
		print('Press ESC to exit.')
		print('Select option (1-6) or press a key: ', end='', flush=True)
		ch = getch()
		print()  # newline after key
		if ch == '\x1b':
			print('Exiting...')
			save_records(students)
			break
		if ch == '1':
			add_student(students)
		elif ch == '2':
			display_students(students)
		elif ch == '3':
			class_statistics(students)
		elif ch == '4':
			search_student(students)
		elif ch == '5':
			save_records(students)
		elif ch == '6':
			students = load_records()
			print(f"Loaded {len(students)} record(s).")
		else:
			print('Invalid selection.')


if __name__ == '__main__':
	try:
		main()
	except KeyboardInterrupt:
		print('\nInterrupted. Saving records and exiting.')
		try:
			# attempt to save from global scope if available
			save_records([])
		except Exception:
			pass

