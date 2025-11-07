# فایل سوم

# ایجاد و افزودن به لیست با متد append()
fruits = ['apple', 'banana', 'cherry']
fruits.append("orange")
print(fruits)

# افزودن یک لیست درون لیست دیگر
a = ["apple", "banana", "cherry"]
b = ["Ford", "BMW", "Volvo"]
a.append(b)
print(a)



# پاک کردن تمام عناصر لیست با متد clear()
fruits = ['apple', 'banana', 'cherry', 'orange']
fruits.clear()
print(fruits)



# گرفتن کپی از لیست با متد copy()
fruits = ['apple', 'banana', 'cherry', 'orange']
x = fruits.copy()
print(x)



# شمارش تعداد تکرار یک مقدار خاص با متد count()
fruits = ['apple', 'banana', 'cherry']
x = fruits.count("cherry")
print(x)

points = [1, 4, 2, 9, 7, 8, 9, 3, 1]
x = points.count(9)
print(x)



# ترکیب دو لیست با متد extend()
fruits = ['apple', 'banana', 'cherry']
cars = ['Ford', 'BMW', 'Volvo']
fruits.extend(cars)
print(fruits)



# یافتن اندیس اولین وقوع یک مقدار در لیست
fruits = ['apple', 'banana', 'cherry']
x = fruits.index("cherry")
print(x)

fruits = ['apple', 'banana', 'cherry', 'kiwi', 'mango', 'orange', 'cherry']
x = fruits.index("cherry", 4)  # جستجو از اندیس ۴ به بعد
print(x)



# درج مقدار در موقعیت مشخص با متد insert()
fruits = ['apple', 'banana', 'cherry']
fruits.insert(1, "orange")
print(fruits)



# حذف عنصر با اندیس مشخص با متد pop()
fruits = ['apple', 'banana', 'cherry']
fruits.pop(1)
print(fruits)

# حذف و بازگرداندن آخرین مقدار لیست
my_list = [10, 20, 30]
x = my_list.pop()
print(my_list)
print(x)



# حذف اولین مقدار مشخص در لیست با remove()
fruits = ['apple', 'banana', 'cherry', 'banana']
fruits.remove("banana")
print(fruits)



# حذف عنصر خاص یا کل لیست با دستور del
my_list = [1, 2, 3]
del my_list[1]
print(my_list)



# معکوس کردن ترتیب عناصر لیست با reverse()
fruits = ['apple', 'banana', 'cherry']
fruits.reverse()
print(fruits)



# مرتب‌سازی لیست به ترتیب صعودی با sort()
cars = ['Ford', 'BMW', 'Volvo']
cars.sort()
print(cars)



# ایجاد تاپل (Tuple)
thistuple = ("apple", "banana", "cherry")
print(thistuple)



# تاپل می‌تواند مقادیر تکراری داشته باشد
thistuple = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple)



# استفاده از تابع tuple() برای ساخت تاپل
thistuple = tuple(("apple", "banana", "cherry"))
print(thistuple)



# دسترسی به عناصر تاپل با اندیس
thistuple = ("apple", "banana", "cherry")
print(thistuple[1])



# اندیس‌گذاری منفی در تاپل
thistuple = ("apple", "banana", "cherry")
print(thistuple[-1])



# برش تاپل (slicing)
thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[2:5])



# بررسی وجود مقدار در تاپل با in
thistuple = ("apple", "banana", "cherry")
if "apple" in thistuple:
    print("Yes, 'apple' is in the fruits tuple")



# تغییر مقدار در تاپل با تبدیل آن به لیست
x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)
print(x)



# افزودن مقدار جدید به تاپل با تبدیل به لیست
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.append("orange")
thistuple = tuple(y)
print(thistuple)



# افزودن یک تاپل به تاپل دیگر
thistuple = ("apple", "banana", "cherry")
y = ("orange",)
thistuple += y
print(thistuple)



# حذف آیتم از تاپل با تبدیل به لیست
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.remove("apple")
thistuple = tuple(y)
print(thistuple)



# باز کردن مقادیر تاپل در متغیرها
fruits = ("apple", "banana", "cherry")
(green, yellow, red) = fruits
print(green)
print(yellow)
print(red)



# باز کردن بخشی از تاپل با *
fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
(green, yellow, *red) = fruits
print(green)
print(yellow)
print(red)



# پیمایش عناصر تاپل با for و while
thistuple = ("apple", "banana", "cherry")
for x in thistuple:
    print(x)

i = 0
while i < len(thistuple):
    print(thistuple[i])
    i += 1



# اتصال تاپل‌ها
tuple1 = ("a", "b", "c")
tuple2 = (1, 2, 3)
tuple3 = tuple1 + tuple2
print(tuple3)

# ضرب تاپل در عدد
fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2
print(mytuple)



# متدهای count() و index() در تاپل
thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
x = thistuple.count(5)
print(x)

x = thistuple.index(8)
print(x)



# ایجاد مجموعه (Set)
thisset = {"apple", "banana", "cherry"}
print(thisset)

# افزودن به مجموعه
thisset.add("orange")
print(thisset)



# افزودن چند عضو از طریق update()
thisset = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}
thisset.update(tropical)
print(thisset)



# حذف اعضای مجموعه
thisset = {"apple", "banana", "cherry"}
thisset.remove("banana")
print(thisset)

thisset.discard("banana")
print(thisset)



# حذف تصادفی یک عضو از مجموعه با pop()
thisset = {"apple", "banana", "cherry"}
x = thisset.pop()
print(x)
print(thisset)



# خالی کردن یا حذف مجموعه
thisset = {"apple", "banana", "cherry"}
thisset.clear()
print(thisset)

thisset = {"apple", "banana", "cherry"}
del thisset



# عملیات مجموعه‌ها (union، intersection، difference)
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = set1.union(set2)
print(set3)

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.intersection(set2)
print(set3)



# استفاده از frozenset برای مجموعه غیرقابل تغییر
mylist = ['apple', 'banana', 'cherry']
x = frozenset(mylist)
print(x)



# تعریف دیکشنری
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict)



# دسترسی به مقدار از طریق کلید
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict["brand"])



# ساخت دیکشنری با dict()
thisdict = dict(name="John", age=36, country="Norway")
print(thisdict)



# متد get و keys
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict.get("model"))
print(thisdict.keys())



# افزودن مقدار جدید به دیکشنری
car = {"brand": "Ford", "model": "Mustang", "year": 1964}
car["color"] = "white"
print(car)



# پیمایش دیکشنری
thisdict = {"brand": "Ford", "model": "Mustang", "year": 1964}
for x, y in thisdict.items():
    print(x, y)



# دیکشنری‌های تو در تو (Nested Dictionary)
myfamily = {
  "child1": {"name": "Emil", "year": 2004},
  "child2": {"name": "Tobias", "year": 2007},
  "child3": {"name": "Linus", "year": 2011}
}
print(myfamily)



# حلقه در دیکشنری تو در تو
for x, obj in myfamily.items():
    print(x)
    for y in obj:
        print(y + ':', obj[y])