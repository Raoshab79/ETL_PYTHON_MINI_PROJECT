try:
	from extract import extract_data
	from transform import clean_text, remove_duplicates, validate_salary, validate_email, increment_salary, generate_kpi
	from load import save_json, save_kpi, insert_employee
except ImportError as e:
	print(f"Error importing modules: {e}")
	raise

employees = extract_data("employees.json")
total_records = len(employees)
employees = list(map(clean_text,employees))
employees = remove_duplicates(employees)
employees = validate_salary(employees)
employees = validate_email(employees)
employees = list(map(increment_salary,employees))
kpi = generate_kpi(employees,total_records)

save_json(employees)

save_kpi(kpi)

insert_employee(employees)


