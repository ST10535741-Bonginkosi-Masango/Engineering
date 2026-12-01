import dis

worker_age = 25
minimum_age = 18

is_eligible = worker_age >= minimum_age

dis.dis(lambda: worker_age >= minimum_age)