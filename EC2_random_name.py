def EC2_random_name():
    import random

    Options = ['ACCOUNTING', 'MARKETING', 'FINOPS']

    department = input('Which department are you in? Accounting, Marketing or FinOps? ').upper()

    if department not in Options:
        print('You are not authorized to use this program. Please contact your administrator.')
        return
    user_choice = int(input('How many EC2 instances do you need names for? '))

    def instance_name(department):
        prefix = department[:3].upper()
        suffix = random.randint(100, 999)
        return f"{prefix}-{suffix}"
    for i in range(user_choice):
        print(instance_name(department))
  

EC2_random_name()



