with open("number.txt","w",encoding="utf-8") as f:
    for i in range(1,11):
        f.write(str(i) + "\n")
        
def number_generator(filename):
    with open(filename,"r",encoding="utf-8") as f:
        for line in f:
            yield int(line.strip())
            
gen = number_generator("number.txt")
even_numbers = filter(lambda x : x%2 == 0,gen)

for num in even_numbers:
    print(num)