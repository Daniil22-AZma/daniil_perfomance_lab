import json

try:
    with open("tests.json", "r", encoding = "ISO-8859-1") as file1:
        tests1 = json.loads(file1.read())

    with open("values.json", "r", encoding = "ISO-8859-1") as file2:
        values1 = json.loads(file2.read())

    for i in range(len(tests1)):
        test = tests1[i]
        for j in range(len(values1)):
            value = values1[j]
            if test["id"] == value["id"]:
                test["value"] = value["value"]
        if len(test) > 0:
            for x in range(len(test)):
                test1 = test[x]
                for y in range(len(values1)):
                    value = values1[y]
                    if test1["id"] == value["id"]:
                        tets["value"] = value["value"]
    with open("report.json", "w", encoding = "ISO-8859-1") as file3:
        json.dump(tests1, file3)

except json.JSONDecodeError as e:
    print("Ошибка, модуль json не смог разобрать содержимое файла!")
    

