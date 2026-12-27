#1
#руками

#2
print("x y z w")
for x in range(2):
    for z in range(2):
        for y in range(2):
            for w in range(2):
                f=not (x and y) or (not z and w)
                if f==0:
                    print(x, y, z, w)

#3
#руками

#4
#руками

#5
def f(x):
    s=''
    while x>0:
        s=str(x%2)+s
        x//=2
    return s
for n in range(1,101):
    b=f(n)
    if b.count('1')%2==0:
        b='10'+b[2::]+'0'
    else:
        b='11'+b[2::]+'1'
    if int(b,2)<=19:
        print(n)

#6
from turtle import*
screensize(5000,5000)
tracer(0)
m=10
rt(45)
for i in range(3):
    rt(45)
    fd(10*m)
    rt(45)
rt(315)
fd(10*m)
rt(90)
fd(20*m)
rt(90)
for i in range(2):
    fd(10*m)
    rt(90)
pu()
for x in range(-50,50):
    for y in range(-50,50):
        goto(x*m,y*m)
        dot(3,'red')
done()

#7
#I=k*i*v*t

#8
from itertools import*
k=0
for i in product(sorted('апрель'),repeat=6):
    k+=1
    if k%2!=0:
        if i[0]!='а' and i[0]!='л' and i.count('п')>=2:
            print(k)
            break
#9
k=0
for s in open('9.txt'):
    a=sorted([int(x) for x in s.split()])
    if a[-1]<a[0]+a[1]+a[2]:
        if a[0]+a[-1]!=a[1]+a[2]:
            k+=1
print(k)
#10
#руками

#11
# ==========================================
# объем памяти
# ==========================================

from math import *
k = 32
n = 10+240
i = ceil(log2(n))
I1 = ceil(k*i/8)
Iv = I1*3200/1024
print(Iv)


# ==========================================
# Макс/мин мощность алфавита
# ==========================================

# 1. Максимально возможная мощность алфавита
from math import *
for n in range(1,1000):
    k = 76
    i = ceil(log2(n))
    num = ceil(k*i/8)
    if num*31598<=1894*1024:
        print(n)

# 2. Минимально возможная мощность алфавита
from math import *
for n in range(1,1000):
    k = 2783
    i = ceil(log2(n))
    num = ceil(k*i/8)
    if num*3_845_627>=11*1024*1024*1024:
        print(n)
        break


# ==========================================
# Макс/мин длина серийного номера
# ==========================================

# 1. Максимально возможная длина серийного номера
from math import *
for k in range(1,1000):
    n = 10+52+458
    i = ceil(log2(n))
    num = ceil(k*i/8)
    if num*862<=276*1024:
        print(k)

# 2. Минимально допустимая длина серийного номера
from math import *
for k in range(1,1000):
    n = 10+52+500
    i = ceil(log2(n))
    num = ceil(k*i/8)
    if num*45_877>49*1024*1024:
        print(k)
        break


# ==========================================
# Кол-во серийных номеров
# ==========================================

from math import *
for x in range(10**6,0,-1):
    k = 378
    n = 10+26+1597
    i = ceil(log2(n))
    num = ceil(k*i/8)
    if num*x<=154*1024*1024:
        print(x)
        break

#12
#руками

#13
# 13.1 ЕГЭ-2026 (Адрес сети, сумма октетов)
# ========================================
from ipaddress import *

net = ip_network('64.237.228.143/255.255.248.0', 0)
print(sum(int(x) for x in str(net[0]).split('.')))


# 13.2 ЕГЭ-2026 (Широковещательный адрес, сумма октетов)
# ========================================
from ipaddress import *

net = ip_network('185.249.55.138/255.255.192.0', 0)
print(sum(int(x) for x in str(net[-1]).split('.')))


# 13.3 Апробация-2026 (Наибольший IP узла без разделителей)
# ========================================
from ipaddress import *

net = ip_network('146.180.173.153/255.192.0.0', 0)
print(str(net[-2]).replace('.', ''))


# 13.4 Открытый вариант-2026 (Наименьший IP узла, сумма октетов)
# ========================================
from ipaddress import *

net = ip_network('68.203.243.87/255.255.224.0', 0)
print(sum(int(x) for x in str(net[1]).split('.')))


# 13.5 М. Ишимов (Наибольшее кол-во единиц в маске)
# ========================================
from ipaddress import *

ans = []
for mask in range(33):
    net = ip_network(f'151.168.147.193/{mask}', 0)
    if str(net.network_address) == '151.168.147.128':
        ans.append(mask)
print(max(ans))


# 13.6 М. Ишимов (Наименьшее кол-во нулей в маске)
# ========================================
from ipaddress import *

ans = []
for mask in range(33):
    net = ip_network(f'193.22.209.132/{mask}', 0)
    if str(net.network_address) == '193.22.209.128':
        ans.append(32 - mask)
print(min(ans))


# 13.7 М. Ишимов (Количество возможных масок)
# ========================================
from ipaddress import *

k = 0
for mask in range(33):
    net = ip_network(f'90.155.69.100/{mask}', 0)
    if str(net.network_address) == '90.155.69.0':
        k += 1
print(k)


# 13.8 Банк/подборка (Наименьший 3-й байт маски)
# ========================================
from ipaddress import *

ans = []
for mask in range(33):
    net = ip_network(f'111.81.208.27/{mask}', 0)
    if str(net.network_address) == '111.81.192.0':
        ans.append(int(str(net.netmask).split('.')[2]))
print(min(ans))


# 13.9 М. Ишимов (Наибольшее кол-во адресов в сети)
# ========================================
from ipaddress import *

ans = []
for mask in range(33):
    net = ip_network(f'120.216.74.153/{mask}', 0)
    if str(net.network_address) == '120.216.0.0':
        ans.append(2 ** (32 - mask))
print(max(ans))


# 13.10 Банк/подборка (Наибольший 3-й байт маски для двух узлов)
# ========================================
from ipaddress import *

ans = []
for mask in range(33):
    net1 = ip_network(f'193.45.192.104/{mask}', 0)
    net2 = ip_network(f'193.45.206.210/{mask}', 0)
    if net1 == net2:
        ans.append(int(str(net1.netmask).split('.')[2]))
print(max(ans))


# 13.11 ЕГЭ-2024 (Кол-во IP, где единиц кратно 5)
# ========================================
from ipaddress import *

net = ip_network('112.160.0.0/255.240.0.0', 0)
k = 0
for ip in net:
    b = f'{ip:b}'
    if b.count('1') % 5 == 0:
        k += 1
print(k)


# 13.12 В. Зарянкин (Кол-во IP, единиц не кратно 6 и конец 101)
# ========================================
from ipaddress import *

net = ip_network('94.253.128.0/255.255.128.0', 0)
k = 0
for ip in net:
    b = f'{ip:b}'
    if b.count('1') % 6 != 0 and b[-3:] == '101':
        k += 1
print(k)


#14

# ==========================================
# 14.50020 Сборник С. С. Крылова 2024 (Выражение с неизвестной цифрой)
# ==========================================

from string import *
for x in printable[:26]:
    for y in printable[:26]:
        s = int(f'132{x}5',26)+int(f'24213',26)
        if s%8==0:
            print(x, s//8)


# ==========================================
# 14.50016 Сборник С. С. Крылова 2024 (Подсчет цифр)
# ==========================================

s = 3**333+3**22-9**111-8
k=0
while s>0:
    if s%3==2:
        k+=1
    s=s//3
print(k)


# ==========================================
# 14.50024 Сборник С. С. Крылова 2025 (Перебор с подсчетом цифр)
# ==========================================

for x in range(1,801):
    s = 7**1040+7**40-x
    k=0
    while s>0:
        if s%7==0:
            k+=1
        s=s//7
    if k==1002:
        print(x)


# ==========================================
# 14.40036 Банк ФИПИ (Перебор с подсчетом цифр)
# ==========================================

# Шаг 1: находим наибольшее количество нулей
ans =[]
for x in range(1,2030+1):
    s = 3**100-x
    k=0
    while s>0:
        if s%3==0:
            k+=1
        s=s//3
    ans.append(k) #находим наиб кол-во нулей
print(max(ans)) #проверка -> 6

# Шаг 2: подставляем найденное максимальное количество нулей (6)
ans =[]
for x in range(1,2030+1):
    s = 3**100-x
    k=0
    while s>0:
        if s%3==0:
            k+=1
        s=s//3
    if k==6: #подставляем
        print(x)
# Вывод: 729, 1458, 1701, 1944, 2025 (наибольшее x = 2025)

#15
# ==========================================
# 15.30028 СтатГрад 28.03.2023 (Поразрядная конъюнкция)
# ==========================================

def f(x):
    return ((x&116!=0) or (x&92!=0))<= ((x&69==0)<=(x&a!=0))
for a in range(1,1000):
    if all(f(x)==1 for x in range(1,1000)):
        print(a)
        break


# ==========================================
# 15.50024 Сборник С. С. Крылова 2025 (ДЕЛ)
# ==========================================

def f(x):
    return x%a==0 or ((200<=x<=250) <= (x%55!=0))
for a in range(1,500):
    if all(f(x)==1 for x in range(1,1000)):
        print(a)


# ==========================================
# 15.50019 Сборник С. С. Крылова 2024 (Графики (x и y))
# ==========================================

def f(x,y):
    return (x<a) and (y<a) and (x*y>601)
for a in range(1,1000):
    if all(f(x,y)==0 for x in range(1,1000) for y in range(1,1000)):
        print(a)


# ==========================================
# 15.40046 Банк ФИПИ (Отрезки)
# ==========================================

def f(a1,a2,x):
    p = 117<=x<=158
    q = 129<=x<=180
    a = a1<=x<=a2
    return p <= ((q and (not a))<= (not p))
for a1 in range(1,300):
    for a2 in range(a1+1, 300):
        if all(f(a1,a2,x)==1 for x in range(1,300)):
            print(a2-a1)
            break

#16

# ==========================================
# Задание 16 (№29348)
# ==========================================

# Способ 1: через sys.setrecursionlimit (используем целочисленное деление)
import sys
sys.setrecursionlimit(500000)
def f(n):
    if n<10: return 1
    if n>=10: return (n+3)*f(n-3)
print((f(247563)//519-477*f(247560))//f(247557))

# Способ 2: через lru_cache(5000) — убираем None, иначе хана компу)
from functools import *
@lru_cache(5000) # убираем None, иначе хана компу)
def f(n):
    if n<10: return 1
    if n>=10: return (n+3)*f(n-3)
for i in range(1,250000):
    f(i)
print((f(247563)//519-477*f(247560))//f(247557))


# ==========================================
# 16.20015 ЕГКР 13.12.2025 (Задачи с двумя функциями)
# ==========================================

# Способ 1: через lru_cache
from functools import *
@lru_cache(None)
def f(n):
    if n>=19: return f(n-4)+3580
    if n<19: return 6*(g(n-7)-36)
@lru_cache(None)
def g(n):
    if n>=248045: return n/20+28
    if n<248045: return g(n+9)-4
for i in range(250000,1,-1):
    g(i)
for i in range(1,1000):
    f(i)
print(f(673))

# Способ 2: через sys.setrecursionlimit
import sys
sys.setrecursionlimit(50000)
def f(n):
    if n>=19: return f(n-4)+3580
    if n<19: return 6*(g(n-7)-36)
def g(n):
    if n>=248045: return n/20+28
    if n<248045: return g(n+9)-4
print(f(673))

# ##########################################################################
# ЗАДАНИЕ 17 — Обработка числовой последовательности
# ##########################################################################

# ==========================================
# 17 № 31124 Основная волна 18.06.26 (Уровень: Базовый)
# ==========================================
a = [int(x) for x in open('17_31124.txt')]
mn = min([x for x in a if x%33==0 and x>0])
ans = []
for x,y in zip(a[0:],a[1:]):
    if x != y and abs(x-y)%mn==0:
        ans.append(x+y)
print(len(ans),max(ans))

# ==========================================
# 17 № 31155 Основная волна 19.06.26 (Уровень: Базовый)
# ==========================================
a = [int(x) for x in open('17_31155.txt')]
kr100 = len([x for x in a if x%100==0])
##print(kr100)
ans = []
for x,y in zip(a[0:],a[1:]):
    if (x<0 or y<0) and x+y<kr100:
        ans.append(x+y)
print(len(ans),max(ans))

# ==========================================
# 17 № 31363 Пересдача 08.07.26 (Уровень: Средний)
# ==========================================
a = [int(x) for x in open('17_31363.txt')]
mx = max([x for x in a if abs(x)%10==3 and 999<abs(x)<10000])

ans = []
for x,y,z in zip(a[0:],a[1:],a[2:]):
    if ((abs(x)%10==3 and 999<abs(x)<10000)+ \
        (abs(y)%10==3 and 999<abs(y)<10000)+ \
        (abs(z)%10==3 and 999<abs(z)<10000))==2 and (x+y+z)>mx:
        ans.append(x+y+z)
print(len(ans),max(ans))

# ==========================================
# 17 № 31225 Резерв 22.06.26 (Уровень: Средний)
# ==========================================
a = [int(x) for x in open('17_31225.txt')]
mx = max([x for x in a if abs(x)%10==9 and 999<abs(x)<10000])
ans = []
for x,y,z in zip(a[0:],a[1:],a[2:]):
    if ((abs(x)%10==9 and 999<abs(x)<10000)+\
        (abs(y)%10==9 and 999<abs(y)<10000)+\
        (abs(z)%10==9 and 999<abs(z)<10000))==2 and (x+y+z)<mx:
        ans.append(x+y+z)
print(len(ans),max(ans))

#18
#руками

# ##########################################################################
# ЗАДАНИЯ 19–21 — Теория игр
# ##########################################################################

# ==========================================
# Задание 19–21 (Простая) — 1 куча (+3 или *5, победа при >= 301)
# ==========================================
def f(s,p):
    if s>=301 or p<0: return p%2==0
    hod = [f(s+3,p-1),f(s*5,p-1)]
    return any(hod) if (p-1)%2==0 else all(hod)
print(19,[s for s in range(1,301) if f(s,2)])
print(20,[s for s in range(1,301) if not f(s,1) and f(s,3)])
print(21,[s for s in range(1,301) if not f(s,2) and f(s,4)])
# Результат:
# 19 [58, 59, 60]
# 20 [12, 55, 56, 57]
# 21 [52, 53, 54]

# ==========================================
# Задание 19–21 (Средняя) — 1 куча на уменьшение (-3, -7 или //3, победа при <= 11)
# ==========================================
def f(s,p):
    if s<=11 or p<0: return p%2==0
    h=[f(s-3,p-1),f(s-7,p-1),f(s//3,p-1)]
    return any(h) if (p-1)%2==0 else all(h)
print(19,sorted([s for s in range(1000,11,-1) if f(s,2)]))
print(20,[s for s in range(1000,11,-1) if not f(s,1) and f(s,3)])
print(21,[s for s in range(1000,11,-1) if not f(s,2) and f(s,4)])
# Результат:
# 19 [36, 37, 38]
# 20 [116, 115, 114, 113, 112, 111, 110, 109, 108, 45, 44, 43, 41, 40, 39]
# 21 [119, 118, 117, 48, 47, 46, 42]

# ==========================================
# Задание 19–21 (Простая) — 2 кучи (+1 или *3, победа при s1+s2 >= 65, старт (6, S))
# ==========================================

# 1. Для задания 19 при неудачном первом ходе Пети (any(h) вместо all(h)):
def f(s1,s2,p):
    if s1+s2>=65 or p<0: return p%2==0
    h=[f(s1+1,s2,p-1),f(s1*3,s2,p-1),f(s1,s2+1,p-1),f(s1,s2*3,p-1)]
    return any(h) if (p-1)%2==0 else any(h)
print(19,[s for s in range(1,59) if f(6,s,2)])

# 2. Для заданий 19, 20, 21 при любой игре противника (all(h)):
def f(s1,s2,p):
    if s1+s2>=65 or p<0: return p%2==0
    h=[f(s1+1,s2,p-1),f(s1*3,s2,p-1),f(s1,s2+1,p-1),f(s1,s2*3,p-1)]
    return any(h) if (p-1)%2==0 else all(h)
print(19,[s for s in range(1,59) if f(6,s,2)])
print(20,[s for s in range(1,59) if not f(6,s,1) and f(6,s,3)])
print(21,[s for s in range(1,59) if not f(6,s,2) and f(6,s,4)])


#23
# ==========================================
# Траектория не содержит числа 7 и содержит 10 (от 25 к 3)
# ==========================================

def f(x,y):
    if x==y: return 1
    if x<y: return 0
    if x==7: return 0
    return f(x-1,y)+f(x-4,y)+f(x//2,y)
print(f(25,10)*f(10,3))


# ==========================================
# 23.30051 СтатГрад 12.05.2025 базовый уровень (Количество программ, Ограничение на траекторию)
# Траектория содержит хотя бы одно из чисел – 14 или 19
# ==========================================

def f(x, y):
    if x == y: return 1
    if x > y or x==7: return 0
    return f(x+3, y)+f(x+5,y)+f(x*2,y)
x14 = f(4,14)*f(14,31)
x19 = f(4,19)*f(19,31)
two = f(4,14)*f(14,19)*f(19,31)
print(x14+x19-two)


# ==========================================
# 23.50026 Сборник С. С. Крылова 2026 (Количество программ)
# Команда «Поменяй местами» (цифра разряда десятков меньше цифры в разряде единиц)
# ==========================================

#x=125(1 сотни[0]индекс, 2 десятки[1]индекс, 5 единицы[3]индекс)
def f(x,y):
    if x==y: return 1
    if x>y: return 0
    s=str(x) #получаем строковое прдеставление x
    if s[1]<s[2]:#если цифра в разряде десятков < цифры в единицах
        return f(x+1,y)+f(int(s[0]+s[2]+s[1]),y)
    else:
        return f(x+1,y)#используем только первую команду
print(f(110,154))

# 24.9753 Основная волна 19.06.23 (Y <= 150, накопление строки)
# ========================================
s = open('24_9753.txt').readline().strip()
m = 0
c = ''
k = 0
for x in s:
    c += x
    if x == 'Y':
        k += 1
    while k > 150:
        if c[0] == 'Y':
            k -= 1
        c = c[1:]
    m = max(m, len(c))
print(m)


# 24.9753 Основная волна 19.06.23 (Y <= 150, двойной цикл)
# ========================================
s = open('24_9753.txt').readline().strip()
m = 0
for i in range(len(s)):
    k = 0
    for j in range(i, len(s)):
        if s[j] == 'Y':
            k += 1
        if k > 150:
            break
        m = max(m, j - i + 1)
print(m)


# 24.10105 Демоверсия 2024 (T == 100, накопление строки)
# ========================================
s = open('24_10105.txt').readline().strip()
m = 0
c = ''
k = 0
for x in s:
    c += x
    if x == 'T':
        k += 1
    while k > 100:
        if c[0] == 'T':
            k -= 1
        c = c[1:]
    if k == 100:
        m = max(m, len(c))
print(m)


# 24.10105 Демоверсия 2024 (T == 100, двойной цикл)
# ========================================
s = open('24_10105.txt').readline().strip()
m = 0
for i in range(len(s)):
    k = 0
    for j in range(i, len(s)):
        if s[j] == 'T':
            k += 1
        if k > 100:
            break
        if k == 100:
            m = max(m, j - i + 1)
print(m)

# 25.27336 А. Сражаев (7 простых множителей, max > суммы остальных)
# ========================================
def fact(x):
    d = []
    i = 2
    while i * i <= x:
        while x % i == 0:
            d.append(i)
            x //= i
        i += 1
    if x > 1:
        d.append(x)
    return d


k = 0
for x in range(3_909_601, 3_910_000):
    if k == 5:
        break
    d = fact(x)
    m = max(d) if d else 0
    if len(d) == 7 and m > sum(d) - m:
        k += 1
        print(x, m)


# 25.17879 Демоверсия 2025 (M = min + max делителей, M % 10 == 4)
# ========================================
def div(x):
    d = set()
    for i in range(2, int(x ** 0.5) + 1):
        if x % i == 0:
            d.add(i)
            d.add(x // i)
    return sorted(d)


k = 0
for x in range(800_001, 801_000):
    if k == 5:
        break
    d = div(x)
    if len(d) > 1:
        M = max(d) + min(d)
        if M % 10 == 4:
            k += 1
            print(x, M)

