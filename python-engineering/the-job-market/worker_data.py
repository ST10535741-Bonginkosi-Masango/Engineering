class Worker:#A class: a blueprint for creating worker objects.#
# sort of like constructor in java. #
    def __init__(self, worker_id, full_name, hourly_rate, availability, badge_level, num_completed_jobs):  #add attributes to the class. The __init__ method is a special method that is called when an object is created from the class. It initializes the attributes of the object.#
        self.worker_id = worker_id  #object attributes  self.whatever attribute listed above then instanstiate it.#
        self.full_name = full_name
        self.hourly_rate = hourly_rate
        self.availability = availability
        self.badge_level = badge_level    # important in python because it allows us to create multiple instances of the class with different values for the attributes.#
        self.num_completed_jobs = num_completed_jobs
    #functions.#
    def display_details(self):
        return {
        "worker_id": self.worker_id, #dictionary#
        "full_name": self.full_name,
        "hourly_rate": self.hourly_rate,
        "availability": self.availability,
        "badge_level": self.badge_level,
        "num_completed_jobs": self.num_completed_jobs
                } #return a dictionary containing the worker's details. #


def create_worker(worker_id, full_name, hourly_rate, availability, badge_level, num_completed_jobs):
    worker = Worker(worker_id, full_name, hourly_rate, availability, badge_level, num_completed_jobs)
    return worker #return the worker object created by the function.#


