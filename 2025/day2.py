def read_txt_file(file_path: str) -> str:
    sum = 0
    with open(file_path, "r") as file:
        lines = file.readlines()
        for line in lines:
            content = line.strip().split("-")
            [left, right] = content
            for i in range(int(left), int(right) + 1):
                size = len(str(i))
                mid = size // 2
                num_str = str(i)
                for k in range(1, mid +1):
                    if ( size % k == 0):
                        arr = [num_str[j:j+k] for j in range(0, size, k)]
                        if ( len(set(arr)) == 1):
                            sum += int(num_str)
                            break
        print(sum)

            
            

print(read_txt_file("playground/list2.txt"))