class Solution(object):
    def isValid(self, s):
        emp = []

        for i in s:
            if i == '(':
                emp.append(')')
            elif i == '[':
                emp.append(']')
            elif i == '{':
                emp.append('}')
            else:
                if emp == []:
                    return False
                if i != emp.pop():
                    return False

        if emp == []:
            return True
        else:
            return False
