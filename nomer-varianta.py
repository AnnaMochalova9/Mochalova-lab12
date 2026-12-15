nume = "Мочалова"
glas = "уеёыаоэяию"
cnt = 0
for i in nume:
    if i in glas:
        cnt += 1
var = (cnt * 15) % 17
print(var)
