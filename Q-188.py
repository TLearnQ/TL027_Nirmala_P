
machines=[
    {"machine":"cpu","total":[80,78,89]},
    {"mac2":"cpu","total":[65,85,56]},
    {"machin3":"cpp","total":[59,40,44]},
    {"machine4":"ram","total":[67,89,44]}
    ]

for i in machines:
    total=total(i["total"])
    if i>=80:
        label="Idle"
    elif i>=60:
        label="Normal"
    elif i>=40:
        label="Busy"
    else:
        label="Overloaded"
    print(i[total],":",label)



