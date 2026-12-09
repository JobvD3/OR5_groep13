"""
This file contains the nessesery functions for the greedy constructive rule
"""

import pandas as pd

def import_data_tasks(file : str, sheet="Sheet1", task="Order", dimension="Surface", task_type="Colour", deadline="Deadline", multiplier="Penalty") -> pd.DataFrame:
    """
    Transforms an excelfile to a suitable pandas.DataFrame to be used to contain the information about the tasks

    Args:
        file(str): The name of the excel file.
        sheet(str): The name of the sheet you want to use, stardard it is "Sheet1"
        task(str): The name of the column that contains the names of the tasks, standard it is "Order"
        dimension(str): The name of the column that contains the dimension of the task, standard it is "Surface"
        task_type(str): The name of the column that contains the type of the task, standard it is "Colour"
        deadline(str): The name of the column that contains the deadline of the task, standard it is "deadline"
        score(str): The name of the column that contains what the score will be if the task does not reach its deadline, standard it is "Penalty"

    Returns
        pandas.DataFrame that contains information about the tasks
    """
    
    df = pd.read_excel(file, sheet)

    tasks = pd.DataFrame()
    tasks["task"] = df[task]
    tasks["dimension"] = df[dimension]
    tasks["type"] = df[task_type]
    tasks["deadline"] = df[deadline]
    tasks["multiplier"] = df[multiplier]

    #Voegt een column toe voor de tijd van het verven
    tasks["score"] = [0.0 for i in range(len(tasks))] 

    #Voegt een column too voor de kleur wissel tijd
    tasks["setup"] = [0.0 for i in range(len(tasks))] 

    #Voegt een column toe voor de start tijd
    tasks["start"] = [0.0 for i in range(len(tasks))] 

    #Voegt een column toe voor de eind tijd
    tasks["end"] = [0.0 for i in range(len(tasks))] 

    #Voegt een column toe voor de opgelopen multiplier van een task
    tasks["objective"] = [0.0 for i in range(len(tasks))]

    #Voegt een column toe om aan te geven dat de task klaar is
    tasks["done"] = [False for i in range(len(tasks))] 

    #Voegt een column toe die aangeft welke worker het heeft gedaan
    tasks["worker"] = ["None" for i in range(len(tasks))] 

    #Sorteert de dataframe op kleur en oppervlakte
    tasks = tasks.sort_values(by = ["type", "dimension"])

    return tasks


def import_data_workers(file : str, sheet="Sheet1", worker="Machine", quality="Speed") -> pd.DataFrame:
    """
    Transforms an excelfile to a suitable pandas.DataFrame to be used to contain the information about the workers that perform the tasks

    Args:
        file(str): The name of the excel file.
        sheet(str): The name of the sheet you want to use, stardard it is "Sheet1"
        worker(str): The name of the column that contains the names of the workers, standard it is "Machine"
        quality(str): The name of the column that contains the quality that the worker performs a task, standard it is "Speed"

    Returns:
        pandas.DataFrame that contains information about the workers
    """

    df = pd.read_excel(file, sheet)

    workers = pd.DataFrame()
    workers["worker"] = df[worker]
    workers["quality"] = df[quality]
    
    #Voegt een column toe die aangeeft welke kleur de worker is
    workers["type"] = ["None" for i in range(len(workers))] 

    #Voegt een column toe voor de totale tijd dat de worker heeft gewerkt
    workers["total_score"] = [0.0 for i in range(len(workers))] 

    #Sorteert de workers op snelheid
    workers = workers.sort_values(by = ["quality"]).reset_index(drop=True)

    return workers

def import_data_setup(file : str, sheet="Sheet1", type1="From colour", type2="To colour", time="Setup time") -> pd.DataFrame:
    """
    Transforms an excelfile to a suitable pandas.DataFrame to be used to contain the information about the times to change from task types

    Args:
        file(str): The name of the excel file.
        sheet(str): The name of the sheet you want to use, stardard it is "Sheet1"
        type1(str): The name of the column that contains the original types, standard it is "From colour"
        type2(str): The name of the column that contains the new types, standard it is "To colour"
        time(str): The name of the column that contains how lopng it will take to change type11 type22, standard it is "Setup time"

    Returns:
        pandas.DataFrame that contains information about the times
    """

    df = pd.read_excel(file, sheet)

    setups = pd.DataFrame()
    setups["type1"] = df[type1]
    setups["type2"] = df[type2]
    setups["time"] = df[time]

    for i in setups["type2"].unique():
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
        A pandas.DataFrame of the tasks of the month
        A pandas.DataFrame of the workers of the month
        A pandas.DataFrame with the setups of the month
    """
    if month.lower() == "september":
        tasks = pd.read_excel("PaintShop - September 2026.xlsx", sheet_name=0)
        workers = pd.read_excel("PaintShop - September 2026.xlsx", sheet_name=1)
        setups = pd.read_excel("PaintShop - September 2026.xlsx", sheet_name=2)
    
    elif month.lower() == "november":
        tasks = pd.read_excel("PaintShop - November 2026.xlsx", sheet_name=0)
        workers = pd.read_excel("PaintShop - November 2026.xlsx", sheet_name=1)
        setups = pd.read_excel("PaintShop - November 2026.xlsx", sheet_name=2)
    
    else:
        print("nope")
        return

    #Voegt een column toe voor de tijd van het verven
    tasks["score"] = [0.0 for i in range(len(tasks))] 

    #Voegt een column too voor de kleur wissel tijd
    tasks["type"] = [0.0 for i in range(len(tasks))] 

    #Voegt een column toe voor de start tijd
    tasks["start"] = [0.0 for i in range(len(tasks))] 

    #Voegt een column toe voor de eind tijd
    tasks["end"] = [0.0 for i in range(len(tasks))] 

    #Voegt een column toe voor de opgelopen multiplier van een task
    tasks["multiplier"] = [0.0 for i in range(len(tasks))]

    #Voegt een column toe om aan te geven dat de task klaar is
    tasks["done"] = [False for i in range(len(tasks))] 

    #Voegt een column toe die aangeft welke worker het heeft gedaan
    tasks["worker"] = ["None" for i in range(len(tasks))] 

    #Sorteert de dataframe op kleur en oppervlakte
    tasks = tasks.sort_values(by = ["type", "dimension"]) 

    #Voegt een column toe die aangeeft welke kleur de worker is
    workers["type"] = ["None" for i in range(len(workers))] 

    #Voegt een column toe voor de totale tijd dat de worker heeft gewerkt
    workers["total_score"] = [0.0 for i in range(len(workers))] 

    #Sorteert de workers op snelheid
    workers = workers.sort_values(by = ["quality"]).reset_index(drop=True) 

    for i in setups["type2"].unique():
        #Voegt de setups toe van geen kleur naar een kleur
        setups.loc[len(setups)] = ["None", i, 0] 
        #Voegt de setups toe van dezelfde kleur naar dezelfde kleur
        setups.loc[len(setups)] = [i, i, 0] 
    return tasks, workers, setups

def choose_worker(workers : pd.DataFrame) -> str:
    """
    Chooses the first availible worker, if multiple workers are availible at the same time,
    pick the fastest one of them.

    Args:
        workers(pandas.DataFrame): The dataframe with information about the workers

    Returns:
        The choosen worker as a string
    """
    worker = workers.sort_values(by = ["total_score", "quality"],
                                    ascending = [True, True]).worker.iloc[0]
    return worker

def type_worker(workers : pd.DataFrame, setups : pd.DataFrame, worker : str) -> dict:
    """
    Makes a dictionary where the keys are the types a worker could change to and where the
    values are the times of the types.

    The dictionary is sorted by the time in ascending task

    Args:
        workers(pandas.DataFrame): The dataframe with information about the workers
        setups(pandas.DataFrame): The dataframe with information about the setups
        worker(str): The chooses worker

    Returns: 
        A dictionary where the keys are the colors and the values are the time for the color switch
    """
    df_type = setups[setups["type1"] == workers.type[workers.worker == worker].iloc[0]].copy()
    df_type = df_type.sort_values("time")
    key = list(df_type["type2"])
    value = list(df_type["time"])
    type = dict(zip(key, value))
    return type

def choose_task(tasks : pd.DataFrame, workers : pd.DataFrame, setups : pd.DataFrame,
                  worker : str) -> pd.Series:
    """
    Chooses the task with the lowest potential multiplier, if multiple tasks have the lowest 
    potential multiplier, then choose the task with the highest multiplier per time unit, if 
    multiple tasks have the highest multiplier per time unit, then choose the one with the lowest
    deadline, if there are multiple with the lowest deadline choose the one with the lowest
    time.

    Args:
        taskds(pandas.DataFrame): The dataframe with information about the tasks
        workers(pandas.DataFrame): The dataframe with information about the workers
        setups(pandas.DataFrame): The dataframe with information about the setups
        worker(str): The chooses worker

    Returns:
        A pandas.Series with information of the choosen task
    """

    df = tasks.loc[tasks.done == False].copy()
    type = type_worker(workers, setups, worker)
    df_worker = workers.loc[workers.worker == worker].copy()

    for row in df.iterrows():
        task_row = row[1]
        time_type_change = type[task_row.type]
        task_row["score"] = task_row.dimension/df_worker.quality.iloc[0]
        task_row["setup"] = time_type_change
        task_row["start"] = df_worker.total_score.iloc[0] + time_type_change
        task_row["end"] = task_row.start + task_row.dimension/df_worker.quality.iloc[0]
        if task_row["end"] > task_row.deadline:
            task_row["objective"] = (task_row.end - task_row.deadline)*task_row.multiplier
        else:
            task_row["objective"] = 0
        df.loc[df.task == task_row.task] = list(task_row)

    df = df.sort_values(by = ["end", "multiplier", "multiplier"], ascending = [True, False, False]) #werkt het best score = 2899.3333333333335
    #df = df.sort_values(by = ["multiplier", "multiplier", "deadline"], ascending = [False, False, True]) #score = 4960.75
    
    choices = df.loc[df.multiplier == df.multiplier.iloc[0]]
    if len(choices) > 1:
        choices = choices.loc[choices.multiplier == choices.multiplier.iloc[0]]
        if len(choices) > 1:
            choices = choices.loc[choices.deadline == choices.deadline.iloc[0]]
            if len(choices) > 1:
                for type in list(type.keys()):
                    choice = choices.loc[choices["type"] == type]
                    if len(choice.index) > 0:
                        choice = choice["task"].iloc[0]
                        break
            else:
                choice = choices["task"].iloc[0]
        else:
            choice = choices["task"].iloc[0]
    else:
        choice = choices["task"].iloc[0]

    choices = choices.loc[choices["task"] == choice]
    choices.loc[choices["task"] == choice, "worker"] = worker
    choices.loc[choices["task"] == choice, "done"] = True
    for row in choices.iterrows():
        s_choice = row[1]
    return s_choice

def update_plan(tasks : pd.DataFrame, workers : pd.DataFrame, s_choice : pd.Series) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Updates the tasks and workers

    Args:
        taskds(pandas.DataFrame): The dataframe with information about the tasks
        workers(pandas.DataFrame): The dataframe with information about the workers
        s_choice(pandas.Series): The pd.Series with information of the choosen task

    Returns:
        A pandas.DataFrame with updated information of the tasks
        A pandas.DataFrame with updated information of the workers
    """
    df_tasks = tasks.copy()
    df_workers = workers.copy()

    df_tasks.loc[df_tasks.task == s_choice.task] = list(s_choice)
    df_workers.loc[df_workers.worker == s_choice.worker, "total_score"] = s_choice["end"]
    df_workers.loc[df_workers.worker == s_choice.worker, "type"] = s_choice['type']
    return df_tasks, df_workers 

def greedy_constructive(tasks : pd.DataFrame, workers : pd.DataFrame, setups : pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    This function runs the greedy constructive heuristic until all tasks are assigned

    Args:
        taskds(pandas.DataFrame): The dataframe with information about the tasks
        workers(pandas.DataFrame): The dataframe with information about the workers
        setups(pandas.DataFrame): The dataframe with information about the setups

    Returns:
        A plan for the tasks as a pandas.DataFrame
        The information of the workers as a pandas.DataFrame
    """
    
    df_tasks = tasks.copy()
    df_workers = workers.copy()

    while len(df_tasks[df_tasks.done == False]) > 0:
        worker = choose_worker(df_workers)
        s_choice = choose_task(df_tasks, df_workers, setups, worker)
        [df_tasks, df_workers] = update_plan(df_tasks, df_workers, s_choice)
    plan_tasks = df_tasks.sort_values(by = ["worker", "start"])
    plan_workers = df_workers.sort_values("worker")
    return plan_tasks, plan_workers
