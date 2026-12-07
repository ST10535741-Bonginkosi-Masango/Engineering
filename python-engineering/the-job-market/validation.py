# usual routine for validating user input.
# Check the data type.
# Clean whitespace.
# Check minimum length.
# Reject digits.
# Accept the remaining input.


def validate_worker_id(worker_id):
    if not isinstance(worker_id, str):
        return False
    worker_id = worker_id.strip()
    if len(worker_id) != 6:
        return False

    if worker_id[:2] != "JOB":
        return False
    elif worker_id [2:6].isdigit() == False:
        return False
    
    if not worker_id:
        return False
    return True

    
def validate_full_name(full_name):
    if not isinstance(full_name, str):
        return False

    full_name = full_name.strip()

    if len(full_name) < 2:
        return False

    for character in full_name:
        if character.isdigit():
            return False

    return True

def valid_hourly_rate(hourly_rate):
    try:
        hourly_rate = float(hourly_rate)
    except (ValueError, TypeError):
        return None, 
    if isinstance(hourly_rate, bool):
        return False   
    if not isinstance(hourly_rate, (int, float)):
        return False

    return True, hourly_rate > 0


def validate_availability(availability):
    if isinstance(availability, str):
        availability = availability.strip().lower()

        valid_values = ["busy" , "available", "unavailable"]
        if availability in valid_values:
            return True
    return False



def validate_badgelevel(badgelevel):

    if not badgelevel:
        return False
    return True


# import java.util.Scanner;


# pciublic class BadgeLevelSorter {
# public static void main(String[] args) 
#     {
#         Scanner input = new Scanner (System.in);
        
#         System.out.println("How many people would you like to rank? ");
#         int numPeople = Integer.parseInt(input.nextLine());
#         String[] workerName = new String[numPeople];
#         int[] numCompleteJobs = new int[numPeople];
        
#         for (int x = 0; x < numPeople; x++)
#         {
#             System.out.println("What is the worker name? ");
#             workerName[x] = input.nextLine();
#             System.out.println("What is their number of completed jobs? ");
#             numCompleteJobs[x] = Integer.parseInt(input.nextLine());
            
#         }
        
#      /*   int key = numCompleteJobs[numPeople]; cant create key outside the loop 
#         Because insertion sort needs a new key every time the loop moves to another worker.
#         */
     
     
     
        
#        /* for (int i = 0; i < numPeople - 1; i++)
#         {
#             for (int k = 0; i < numPeople - i - 1; k++)
#             {
#                 if (key < numCompleteJobs[numPeople - 1])
#                 {
#                     int temp = key;
                    
                    
#                 }
#             }
#         }this is an insertion sort logic, redone*/
       
       
#        for (int i = 1; i < numPeople; i++)
#        {
#            int keyJob = numCompleteJobs[i];
#            String keyName = workerName[i];
           
#            int j = i - 1;
           
          
#             while (j >= 0 && numCompleteJobs[j] < keyJob)//cant use a do while bcs we need to check condition first//
#             {
#                numCompleteJobs[j + 1] = numCompleteJobs[j];
#                workerName[j+1] = workerName[j];
#                j--;  
#            } 
           
#            workerName[j + 1] = keyName;
#            numCompleteJobs[j + 1] = keyJob;
           
           
                   
           
#        }
       
#        System.out.println("\nJOB MARKET LEADERBOARD");

#        for (int i = 0; i < numPeople; i++)
#        {
#             System.out.println((i + 1) + ". " + workerName[i] + " - " + numCompleteJobs[i] + " jobs");
     
#        }
        
#     }
# }

