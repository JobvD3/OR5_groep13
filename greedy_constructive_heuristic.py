"""
This file contains the nessesery functions for the greedy constructive rule
"""

import pandas as pd

def import_data_tasks(file : str, sheet="Sheet1", task="Order", size="Surface", task_type="Colour", deadline="Deadline", penalty="Penalty") -> pd.DataFrame:
    """
    Transforms an excelfile to a suitable pandas.DataFrame to be used to contain the information about the tasks

    Args:
        file(str): The name of the excel file.
        sheet(str): The name of the sheet you want to use, stardard it is "Sheet1"
        task(str): The name of the column that contains the names of the tasks, standard it is "Order"
        size(str): The name of the column that contains the size of the order, standard it is "Surface"
        task_type(str): The name of the column that contains the type of the order, standard it is "Colour"
        deadline(str): The name of the column that contains the deadline of the order, standard it is "Deadline"
        penalty(str): The name of the column that contains what the penalty will be if the order does not reach its deadline, standard it is "Penalty"

    Returns
        pandas.DataFrame that contains information about the tasks
    """
    
    df = pd.read_excel(file, sheet)

    tasks = pd.DataFrame()
    tasks["Orders"] = df[task]
    tasks["Surface"] = df[size]
    task["Colour"] = df[task_type]
    task["Deadline"] = df[deadline]
    task["Penalty"] = df[penalty]

    #Voegt een column toe voor de tijd van het verven
    tasks["Duration"] = [0.0 for i in range(len(tasks))] 

    #Voegt een column too voor de kleur wissel tijd
    tasks["Setup_time"] = [0.0 for i in range(len(tasks))] 

    #Voegt een column toe voor de start tijd
    tasks["Start"] = [0.0 for i in range(len(tasks))] 

    #Voegt een column toe voor de eind tijd
    tasks["End"] = [0.0 for i in range(len(tasks))] 

    #Voegt een column toe voor de opgelopen penalty van een order
    tasks["Penalty_order"] = [0.0 for i in range(len(tasks))]

    #Voegt een column toe om aan te geven dat de order klaar is
    tasks["Done"] = [False for i in range(len(tasks))] 

    #Voegt een column toe die aangeft welke machine het heeft gedaan
    tasks["Machine"] = ["None" for i in range(len(tasks))] 

    #Sorteert de dataframe op kleur en oppervlakte
    tasks = tasks.sort_values(by = ["Colour", "Surface"])

    return tasks


def import_data_workers(file : str, sheet="Sheet1", worker="Machine", speed="Speed") -> pd.DataFrame:
    """
    Transforms an excelfile to a suitable pandas.DataFrame to be used to contain the information about the workers that perform the tasks

    Args:
        file(str): The name of the excel file.
        sheet(str): The name of the sheet you want to use, stardard it is "Sheet1"
        worker(str): The name of the column that contains the names of the workers, standard it is "Machine"
        speed(str): The name of the column that contains the speed that the worker performs a task, standard it is "Speed"

    Returns:
        pandas.DataFrame that contains information about the workers
    """

    df = pd.read_excel(file, sheet)

    workers = pd.DataFrame()
    workers["Machine"] = df[worker]
    workers["Speed"] = df[speed]
    
    #Voegt een column toe die aangeeft welke kleur de machine is
    workers["Colour"] = ["None" for i in range(len(workers))] 

    #Voegt een column toe voor de totale tijd dat de machine heeft gewerkt
    workers["Total_time"] = [0.0 for i in range(len(workers))] 

    #Sorteert de workers op snelheid
    workers = workers.sort_values(by = ["Speed"]).reset_index(drop=True)

    return workers

def import_data_setup(file : str, sheet="Sheet1", type1="From colour", type2="To colour", time="Setup time") -> pd.DataFrame:
    """
    Transforms an excelfile to a suitable pandas.DataFrame to be used to contain the information about the setup times to change from task types

    Args:
        file(str): The name of the excel file.
        sheet(str): The name of the sheet you want to use, stardard it is "Sheet1"
        type1(str): The name of the column that contains the original types, standard it is "From colour"
        type2(str): The name of the column that contains the new types, standard it is "To colour"
        time(str): The name of the column that contains how lopng it will take to change from type1 to type2, standard it is "Setup time"

    Returns:
        pandas.DataFrame that contains information about the setup times
    """

    df = pd.read_excel(file, sheet)

    setups = pd.DataFrame()
    setups["From colour"] = df[type1]
    setups["To colour"] = df[type2]
    setups["Setup time"] = df[time]

    for i in setups["To colour"].unique():
        #Voegt de setups toe van geen kleur naar een kleur
        setups.loc[len(setups)] = ["None", i, 0] 
        #Voegt de setups toe van dezelfde kleur naar dezelfde kleur
        setups.loc[len(setups)] = [i, i, 0]

    return setups

def import_data_month(month : str) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]|None:
    """
    Imports the data of the requested month and adds essential columns

    Args:
        month(str): the month of the chosen data

    Returns:
        A pandas.DataFrame of the orders of the month
        A pandas.DataFrame of the machines of the month
        A pandas.DataFrame with the setups of the month
    """
    if month.lower() == "september":
        orders = pd.read_excel("PaintShop - September 2026.xlsx", sheet_name=0)
        machines = pd.read_excel("PaintShop - September 2026.xlsx", sheet_name=1)
        setups = pd.read_excel("PaintShop - September 2026.xlsx", sheet_name=2)
    
    elif month.lower() == "november":
        orders = pd.read_excel("PaintShop - November 2026.xlsx", sheet_name=0)
        machines = pd.read_excel("PaintShop - November 2026.xlsx", sheet_name=1)
        setups = pd.read_excel("PaintShop - November 2026.xlsx", sheet_name=2)
    
    else:
        print("nope")
        return

    #Voegt een column toe voor de tijd van het verven
    orders["Duration"] = [0.0 for i in range(len(orders))] 

    #Voegt een column too voor de kleur wissel tijd
    orders["Setup_time"] = [0.0 for i in range(len(orders))] 

    #Voegt een column toe voor de start tijd
    orders["Start"] = [0.0 for i in range(len(orders))] 

    #Voegt een column toe voor de eind tijd
    orders["End"] = [0.0 for i in range(len(orders))] 

    #Voegt een column toe voor de opgelopen penalty van een order
    orders["Penalty_order"] = [0.0 for i in range(len(orders))]

    #Voegt een column toe om aan te geven dat de order klaar is
    orders["Done"] = [False for i in range(len(orders))] 

    #Voegt een column toe die aangeft welke machine het heeft gedaan
    orders["Machine"] = ["None" for i in range(len(orders))] 

    #Sorteert de dataframe op kleur en oppervlakte
    orders = orders.sort_values(by = ["Colour", "Surface"]) 

    #Voegt een column toe die aangeeft welke kleur de machine is
    machines["Colour"] = ["None" for i in range(len(machines))] 

    #Voegt een column toe voor de totale tijd dat de machine heeft gewerkt
    machines["Total_time"] = [0.0 for i in range(len(machines))] 

    #Sorteert de machines op snelheid
    machines = machines.sort_values(by = ["Speed"]).reset_index(drop=True) 

    for i in setups["To colour"].unique():
        #Voegt de setups toe van geen kleur naar een kleur
        setups.loc[len(setups)] = ["None", i, 0] 
        #Voegt de setups toe van dezelfde kleur naar dezelfde kleur
        setups.loc[len(setups)] = [i, i, 0] 
    return orders, machines, setups

def choose_machine(machines : pd.DataFrame) -> str:
    """
    Chooses the first availible machine, if multiple machines are availible at the same time,
    pick the fastest one of them.

    Args:
        machines(pandas.DataFrame): The dataframe with information about the machines

    Returns:
        The choosen machine as a string
    """
    machine = machines.sort_values(by = ["Total_time", "Speed"],
                                    ascending = [True, True]).Machine.iloc[0]
    return machine

def setup_time_machine(machines : pd.DataFrame, setups : pd.DataFrame, machine : str) -> dict:
    """
    Makes a dictionary where the keys are the colours a machine could change to and where the
    values are the setup times of the colours.

    The dictionary is sorted by the setup time in ascending order

    Args:
        machines(pandas.DataFrame): The dataframe with information about the machines
        setups(pandas.DataFrame): The dataframe with information about the setups
        machine(str): The chooses machine

    Returns: 
        A dictionary where the keys are the colors and the values are the setup time for the color switch
    """
    df_setup_time = setups[setups["From colour"] == machines.Colour[machines.Machine == machine].iloc[0]].copy()
    df_setup_time = df_setup_time.sort_values("Setup time")
    #print(df_setup_time)
    key = list(df_setup_time["To colour"])
    value = list(df_setup_time["Setup time"])
    setup_time = dict(zip(key, value))
    return setup_time

def choose_order(orders : pd.DataFrame, machines : pd.DataFrame, setups : pd.DataFrame,
                  machine : str) -> pd.Series:
    """
    Chooses the order with the lowest potential penalty, if multiple orders have the lowest 
    potential penalty, then choose the order with the highest penalty per time unit, if 
    multiple orders have the highest penalty per time unit, then choose the one with the lowest
    deadline, if there are multiple with the lowest deadline choose the one with the lowest
    setup time.

    Args:
        orderds(pandas.DataFrame): The dataframe with information about the orders
        machines(pandas.DataFrame): The dataframe with information about the machines
        setups(pandas.DataFrame): The dataframe with information about the setups
        machine(str): The chooses machine

    Returns:
        A pandas.Series with information of the choosen order
    """

    df = orders.loc[orders.Done == False].copy()
    setup_time = setup_time_machine(machines, setups, machine)
    #print(setup_time)
    df_machine = machines.loc[machines.Machine == machine].copy()

    for row in df.iterrows():
        order = row[1]
        time_colour_change = setup_time[order.Colour]
        order.Duration = order.Surface/df_machine.Speed.iloc[0]
        order.Setup_time = time_colour_change
        order.Start = df_machine.Total_time.iloc[0] + time_colour_change
        order.End = order.Start + order.Surface/df_machine.Speed.iloc[0]
        if order.End > order.Deadline:
            order.Penalty_order = (order.End - order.Deadline)*order.Penalty
        else:
            order.Penalty_order = 0
        df.loc[df.Order == order.Order] = list(order)

    df = df.sort_values(by = ["End", "Penalty_order", "Penalty"], ascending = [True, False, False]) #werkt het best score = 2899.3333333333335
    #df = df.sort_values(by = ["Penalty_order", "Penalty", "Deadline"], ascending = [False, False, True]) #score = 4960.75
    
    choices = df.loc[df.Penalty_order == df.Penalty_order.iloc[0]]
    if len(choices) > 1:
        choices = choices.loc[choices.Penalty == choices.Penalty.iloc[0]]
        if len(choices) > 1:
            choices = choices.loc[choices.Deadline == choices.Deadline.iloc[0]]
            if len(choices) > 1:
                for colour in list(setup_time.keys()):
                    choice = choices.loc[choices.Colour == colour]
                    if len(choice.index) > 0:
                        choice = choice.Order.iloc[0]
                        break
            else:
                choice = choices.Order.iloc[0]
        else:
            choice = choices.Order.iloc[0]
    else:
        choice = choices.Order.iloc[0]

    choices = choices.loc[choices.Order == choice]
    choices.loc[choices.Order == choice, "Machine"] = machine
    choices.loc[choices.Order == choice, "Done"] = True
    for row in choices.iterrows():
        s_choice = row[1]
    return s_choice

def update_plan(orders : pd.DataFrame, machines : pd.DataFrame, s_choice : pd.Series) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Updates the orders and machines

    Args:
        orderds(pandas.DataFrame): The dataframe with information about the orders
        machines(pandas.DataFrame): The dataframe with information about the machines
        s_choice(pandas.Series): The pd.Series with information of the choosen order

    Returns:
        A pandas.DataFrame with updated information of the orders
        A pandas.DataFrame with updated information of the machines
    """
    df_orders = orders.copy()
    df_machines = machines.copy()

    df_orders.loc[df_orders.Order == s_choice.Order] = list(s_choice)
    df_machines.loc[df_machines.Machine == s_choice.Machine, "Total_time"] = s_choice.End
    df_machines.loc[df_machines.Machine == s_choice.Machine, "Colour"] = s_choice.Colour
    return df_orders, df_machines 

def greedy_constructive(orders : pd.DataFrame, machines : pd.DataFrame, setups : pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    This function runs the greedy constructive heuristic until all tasks are assigned

    Args:
        orderds(pandas.DataFrame): The dataframe with information about the orders
        machines(pandas.DataFrame): The dataframe with information about the machines
        setups(pandas.DataFrame): The dataframe with information about the setups

    Returns:
        A plan for the orders as a pandas.DataFrame
        The information of the machines as a pandas.DataFrame
    """
    
    df_orders = orders.copy()
    df_machines = machines.copy()

    while len(df_orders[df_orders.Done == False]) > 0:
        machine = choose_machine(df_machines)
        s_choice = choose_order(df_orders, df_machines, setups, machine)
        print(s_choice)
        [df_orders, df_machines] = update_plan(df_orders, df_machines, s_choice)
    plan_orders = df_orders.sort_values(by = ["Machine", "Start"])
    plan_machines = df_machines.sort_values("Machine")
    return plan_orders, plan_machines
