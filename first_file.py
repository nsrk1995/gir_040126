import sys
if len(sys.argv) == 3:
    a =int(sys.argv[1])
    b =int( sys.argv[2])
else:
    print("Missing arguements")
    exit()

print(f" value of a = {a}")
print(f" value of b = {b}")      
c = a+b
print(f"result = {c}")

# Open the file in write mode ('w')
with open('output.txt', 'w') as f:
    # Use the write() method, explicitly adding newlines
    f.write(f"Value of a = {a}.\n")
    f.write(f"Value of b = {b}.\n")
    f.write(f"result of a+b={c}.\n")
# The file is automatically closed upon exiting the 'with' block

