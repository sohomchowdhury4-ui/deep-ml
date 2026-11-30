def label_encode_ordinal(values: list, order: list) -> list:
    dic ={}
    for index, value in enumerate(order):
        dic[value] = index
    print(dic)
    result =[]
    for i in values:
        if i in dic:
            result.append(dic[i])
        else:
            result.append(-1)
    return result
values = ['medium', 'small', 'large', 'small']
order = ['small', 'medium', 'large']