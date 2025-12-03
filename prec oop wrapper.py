print('----Python OOP project----Employee management System---- ')
print ('chose your option')

person=[]
employee=[]#E_name[0]#E_age[1]#E_id[2]#E_salary[3]
manager=[]#m_name[0] m_age[1] m_id[2] m_salary[3] m_department[4]


class Employee:
    def __init__(self,employee_id,name,age,salary):
        self.employee_id=employee_id
        self.name=name
        self.age=age
        self.salary=salary
    def display(self):
        print('Employee details')
        print("Name: ",self.name)
        print("Age: ",self.age)
        print("Employee ID: ",self.employee_id)
        print("Salary: ",self.salary)

class Manager(Employee):
    def __init__(self,employee_id,name,age,salary,department):
        super().__init__(employee_id,name,age,salary)
        self.department=department

    def display(self):
        print('Manager details')
        print("Name: ",self.name)
        print("Age: ",self.age)
        print("Employee ID: ",self.employee_id)
        print("Salary: ",self.salary)
        print("Department",self.department)

class Devloper(Employee):
    def __init__(self,employee_id,name,age,salary,department,programinig_language):
        super().__init__(employee_id,name,age,salary,department,programinig_language)
        self.programing_language=programinig_language
        pass
while True:
    print('1.Create a person')
    print('2.Create an Employee')
    print('3.Create a Manager ')
    print('4.Show details')
    print('5.Exit')
    number=int(input('Enter your choice'))

    match number:
        case 1:#creat person
            name=input('Enter name: ')
            age=int(input('Enter age: '))
            person.append(name)
            person.append(age)  
            print('the person created with name:',name,'and age:',age)
            print('-------chose another option------------')

        case 2:#Create an Employee
             e_name=input('Enter name: ')
             e_age=int(input('Enter age: '))
             e_id=int(input('Entre employee id'))
             e_salary=float(input('Enter employee salary'))
             employee.append(e_name)
             employee.append(e_age)
             employee.append(e_id)
             employee.append(e_salary)
             print(employee)
             print('the Employee created with name:',e_name,'and age:',e_age,'and ID:',e_id,'and Salary',e_salary)
             print('-------chose another option------------')
             emp = Employee(employee[2],employee[0],employee[1],employee[3])

        case 3:#Create a Manager 
             m_name=input('Enter name: ')
             m_age=int(input('Enter age: '))
             m_id=int(input('Entre employee id'))
             m_salary=float(input('Enter employee salary'))
             m_Department=(input('Enter Department'))
             manager.append(m_name)
             manager.append(m_age)
             manager.append(m_id)
             manager.append(m_salary)
             manager.append(m_Department)
             print('the Manager created with name:',m_name,'and age:',m_age,'and ID:',m_id,'and Salary',m_salary,'and Department:',m_Department)
             mng = Manager(manager[2],manager[0],manager[1],manager[3],manager[4])

        case 4:#show details
            while True:
                print('choose details to show')
                print('1.person') 
                print('2.Employee')
                print('3.Manager')
                option=int(input('enter your choice'))
                match option:
                    case 1:
                        print('person name: ',person[0])
                        print('person age: ',person[1])
                    case 2:
                        emp.display()
                    case 3:
                        mng.display()
        case 5:#Exit
            print('ending the system. All resources  have been freed')            
            break




