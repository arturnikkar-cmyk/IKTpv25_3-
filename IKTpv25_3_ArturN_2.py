for i in range(15):
    arv=input("siseta arv: ")
    try:
        int_arv = int(arv)
        print(f"{arv} ei ole täisarv.")
print(f"sisetatud {t_arvud} täisarvu.")

t_arvud = 0
i = 0
while i < 15:
    arv = input("siseta arv: ")
    try:
        int_arv = int(arv)
        print(arv, "on taisarv.")
        t_arvud += 1
    except:
        print(arv, "ei ole taisarv.")
    i += 1

if count == 15: break
print(f"{t_arvud} on täisarv.")

t_arvud = 0
i = 0

while True:
    arv = input("siseta arv: ")
    try:
        int_arv = int(arv)
        print(arv, "on taisarv.")
        t_arvud += 1
    except:
        print(arv, "ei ole taisarv.")
    i += 1
    if i == 15:
        break

print(f"{t_arvud} on täisarv.")
A = int(input("siseta A: "))
s = 0
for i in range(1, A+1):
    s = s + i
print("summa on", s)
A = int(input("siseta A: "))
s = 0
i = 1
while True:
    s = s + i
    i += 1
    if i > A:
        break

print("summa on", s)
