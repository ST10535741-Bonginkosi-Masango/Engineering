import sys#gives program access to information about
#interpreter and execution environment
import platform#gives information on OS and python
#implementation
print("JOBMARKETT ENGINEERING ENVIRONMENT")
print("________________________________")

print("Python version:", sys.version)
print("Python executable:", sys.executable)#this identifies the interpreter
#executable actually runnning program

print("Python implementation:", platform.python_implementation())
print("Operating system:", platform.system())
print("Architecture:", platform.architecture())