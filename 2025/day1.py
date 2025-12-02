
# final solution
def read_txt_file(file_path: str) -> str:
    with open(file_path, "r") as file:
        lines = file.readlines()
        start = 50
        c = 0
        for line in lines:
            content = line.strip()
            r, num = content[0] , content[1:]
            if r == "L":
                #start -= int(num)
                for i in range(int(num)):
                    start -= 1
                    start = start % 100
                    if start == 0:
                        c += 1
                
            elif r == "R":
                for i in range(int(num)):
                    start += 1
                    start = start % 100
                    if start == 0:
                        c += 1
            
    return c




print(read_txt_file("playground/list.txt"))