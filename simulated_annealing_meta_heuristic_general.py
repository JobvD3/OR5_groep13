"""
Here you will find the functions for simulated annealing
"""

import math as m
import numpy as np
import pandas as pd

def get_setup(type1 : str, type2 : str, setups : pd.DataFrame) -> float|int:
    """
    This function will give you the time that it takes to switch a worker from type1 type2 

    Args:
        type1(str): Is the present type
        type2(str): Is the type you want to change to
        setups(pandas.DataFrame): Is the dataframe with the information of the setups
    
    Returns:
        The time that it takes to switch from type1 to type2
    """
    types = setups.loc[((setups["type1"] == type1) & (setups["type2"] == type2)), "time"].iloc[0]

    return types

def calculate_plan(tasks : pd.DataFrame, workers : pd.DataFrame, setups : pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    This function will update the columns of the tasks and workers

    Args:
        tasks(pandas.DataFrame): The dataframe with information about the tasks
        workers(pandas.DataFrame): The dataframe with information about the workers
        setups(pandas.DataFrame): The dataframe with the information of the setups
    
    Returns:
        A recalculated tasks plan
        The objective of the plan which is the sum of all the data in the objective column
        A recalculated workers dataframe
    """

    df_o = tasks.sort_values(["worker", "start"], ascending=[True, True]).copy()
    df_m = workers.copy()

    for worker in df_m["worker"]:
        quality = df_m.loc[df_m["worker"] == worker, "quality"].iloc[0]

        score = []
        setup = []
        start = [0]
        end = []
        objective = []
        
        df_om = df_o.loc[df_o["worker"] == worker]
        previous_color = df_om["type"].iloc[0]
        for row in df_om.iterrows():
            task_row = row[1]
            score.append(task_row["dimension"]/quality)
            setup.append(get_setup(previous_color, task_row["type"], setups))
            start[-1] += setup[-1]
            end.append(start[-1] + score[-1])
            start.append(end[-1])
            if end[-1] > task_row["deadline"]:
                objective.append((end[-1] - task_row["deadline"])*task_row["multiplier"])
            else:
                objective.append(0)

            previous_color = task_row.type

        df_o.loc[df_o["worker"] == worker, "score"] = score
        df_o.loc[df_o["worker"] == worker, "setup"] = setup
        df_o.loc[df_o["worker"] == worker, "start"] = start[:-1]
        df_o.loc[df_o["worker"] == worker, "end"] = end
        df_o.loc[df_o["worker"] == worker, "objective"] = objective

        df_m.loc[df_m["worker"] == worker, "total_score"] = end[-1]
        df_m.loc[df_m["worker"] == worker, "type"] = task_row["type"]

    return df_o, sum(df_o["objective"]), df_m


def switch_rows(rowA : int, rowB : int, dataframe : pd.DataFrame) -> pd.DataFrame:
    """
    This function will switch two rows of a dataframe

    Args:
        rowA(int): Is the position of rowA 
        rowB(int): Is the position of rowB
        dataframe(pandas.DataFrame): Is the dataframe where the rows will be switched

    Returns:
        The dataframe with the switched rows
    """
    df = dataframe.copy()

    rng = np.random.default_rng(seed=42)

    rowa = df.iloc[rowA]
    rowb = df.iloc[rowB]

    df.iloc[rowA] = rowb
    df.iloc[rowB] = rowa

    rows = [rowA, rowB]
    for i in rows:
        if i - 1 >= 0 and i + 1 < len(df):
            worker1 = df.iloc[i - 1, -1]
            worker2 = df.iloc[i + 1, -1]
        elif i - 1 >= 0:
            worker1 = df.iloc[i - 1, -1]
            worker2 = worker1
        else:
            worker2 = df.iloc[i + 1, -1]
            worker1 = worker2

        if (worker1 == worker2) or (len(df.loc[df["worker"] == worker1]) < len(df.loc[df["worker"] == worker2])):
            df.iloc[i, -1] = worker1
        elif (len(df.loc[df["worker"] == worker1]) > len(df.loc[df["worker"] == worker2])):
            df.iloc[i, -1] = worker2
        elif rng.random() > 0.5:
            df.iloc[i, -1] = worker1
        else:
            df.iloc[i, -1] = worker2

    return df


def simulated_annealing(tasks : pd.DataFrame, workers : pd.DataFrame, setups : pd.DataFrame, initial_q=1000, max_iterations=1000000, nmr_it_q=1000, alpha=0.9) -> tuple[pd.DataFrame, list, list]:
    """
    This function will perform a simulated annealing over the selected dataframe

    Args:
        tasks(pandas.DataFrame): This is the dataframe with the information of the tasks
        workers(pandas.DataFrame): This is the dataframe with the information of the workers
        setups(pandas.DataFrame): This is the dataframe with the information of the setups
        initial_q(int): The initial heat of the model standard is 1000
        max_iterations(int): The maximum number of iterations of the model standard is 1000000
        nmr_it_q(int): The number of iterations before q gets lowered
        alpha(float): The factor with which q will be reduced needs to be smaller than 1 standard is 0.9

    Returns:
        Hopefully an improved solution...
        A list with all candidate solutions
        A list with all accepted solutions
        A list with the best solution at an iteration
    """
    df = tasks.copy()
    df = df.sort_values(["worker", "start"], ascending=[True, True])

    rng = np.random.default_rng(seed=42)

    q = initial_q

    best = [df, sum(df["objective"])]
    current = best

    best_list = [best[1]]
    current_list = [current[1]]
    candidate_list = [current[1]]

    it = 0
    while it <= max_iterations:
        new_current = False
        while new_current == False:
            random_list = np.arange(len(df))
            rng.shuffle(random_list)

            i_it = 0
            for i in random_list[:-1]:
                i_it += 1
                for j in random_list[i_it + 1:]:
                    new_o = switch_rows(i,j,current[0])
                    new = calculate_plan(new_o, workers, setups)[:-1]

                    it += 1
                    if it%nmr_it_q == 0:
                        q = q*alpha

                    d_obj = current[1] - new[1]
                    
                    if (d_obj >= 0) or m.e**(d_obj/q) > rng.random():
                        current = new
                        new_current = True
                        if current[1] <= best[1]:
                            best = current

                    candidate_list.append(new[1])
                    current_list.append(current[1])
                    best_list.append(best[1])

                    if new_current == True:
                        break

                if new_current == True:
                    break

    return best, candidate_list, current_list, best_list
