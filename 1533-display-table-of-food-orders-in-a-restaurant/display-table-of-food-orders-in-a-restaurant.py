class Solution:
    def displayTable(self, orders: List[List[str]]) -> List[List[str]]:
        set_dish=set()
        tabno=set()
        for i in orders:
            tabno.add(int(i[1]))
            set_dish.add(i[2])
        tabno=sorted(list(tabno))
        tabno=[str(x) for x in tabno]
        set_dish=sorted(list(set_dish))

        def value_adding(i,fin):
            dict1=dict.fromkeys(set_dish,0)
            for val in orders:
                if val[1]==tabno[i]:
                    dict1[val[2]]+=1
            lis=[tabno[i]]
            for ke,val in dict1.items():
                lis.append(str(val))
            fin.append(lis)
            return fin
        sol=[['Table']]
        sol[0].extend(list(set_dish))
        for k in range(len(tabno)):
            sol=value_adding(k,sol)
        return sol