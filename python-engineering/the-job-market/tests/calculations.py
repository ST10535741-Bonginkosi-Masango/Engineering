def badge_calculator(num_people, full_name, num_completed_jobs):
    for i in range(num_people):
        worker_name = input(f"Enter the name of worker {i + 1}: ").strip()
        completed = int(input(f"Enter the number of completed jobs for {worker_name}: "))
        full_name.append(worker_name)
        num_completed_jobs.append(completed)

    for i in range(num_people):
        if num_completed_jobs[i] >= 10:
            badge_level = "Gold"
        elif num_completed_jobs[i] >= 5:
            badge_level = "Silver"
        else:
            badge_level = "Bronze"

        print(
            f"{full_name[i]} has completed {num_completed_jobs[i]} jobs "
            f"and earned a {badge_level} badge."
        )


num_people = int(input("How many people would you like to rank? "))
full_name = []
num_completed_jobs = []

badge_calculator(num_people, full_name, num_completed_jobs)
