
from unittest import case


def cal_salary():
    basic_sal = 45000;

    hra = 0.20 * basic_sal;
    da = 0.10 * basic_sal;

    gross_sal = basic_sal + hra + da

    if(gross_sal >= 50000):
        bouns = 0.05 * gross_sal;
    else:
        bouns = 0.02 * gross_sal;

    final_sal = gross_sal + bouns

    print(f"basic sal = {basic_sal}")
    print(f"gross sal = {gross_sal}")
    print(f"bonus = {bouns}")
    print(f"final sal = {final_sal}")


cal_salary()



