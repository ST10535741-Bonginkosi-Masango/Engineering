def validate_worker_id(worker_id):
    if not worker_id:
        return False
    return True

def validate_full_name(full_name):
    if not full_name:
        return False
    return True
def validate_hourly_rate(hourly_rate):
    if  hourly_rate <= 0:
        return False
    return True
def validate_availability(availability):
    if not availability:
        return False
    return True



def validate_badgelevel(badgelevel):
    if not badgelevel:
        return False
    return True


# import java.util.Scanner;


# public class BadgeLevelSorter {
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

