"""
Python Core Data Structures & Comprehensions
"""
numbers = list(range(1, 11))
evens_squared = [n ** 2 for n in numbers if n % 2 == 0]
print(f"Original numbers: {numbers}")
print(f"Even squares: {evens_squared}")

tech_map = {"frontend": ["HTML", "CSS", "JS"], "backend": ["Python", "C++", "C#"]}
all_skills = {skill for cat in tech_map.values() for skill in cat}
print(f"Unique engineering skills: {sorted(all_skills)}")
