import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

def build_system():
    # inputs universe
    income_stability_range    = np.arange(0, 101, 1)
    debt_to_income_range      = np.arange(0, 1.01, 0.01)
    payment_history_range     = np.arange(0, 101, 1)
    employment_years_range    = np.arange(0, 41, 1)
    credit_utilization_range  = np.arange(0, 1.01, 0.01)
    assets_value_range        = np.arange(0, 101, 1)

    # output universe
    credit_risk_range         = np.arange(0, 101, 1)

    # ctrl.Antecedent makes understand the computer that value is an input
    income_stability   = ctrl.Antecedent(income_stability_range, 'income_stability')
    debt_to_income     = ctrl.Antecedent(debt_to_income_range, 'debt_to_income')
    payment_history    = ctrl.Antecedent(payment_history_range, 'payment_history')
    employment_years   = ctrl.Antecedent(employment_years_range, 'employment_years')
    credit_utilization = ctrl.Antecedent(credit_utilization_range, 'credit_utilization')
    assets_value       = ctrl.Antecedent(assets_value_range, 'assets_value')

    # ctrl.Consequent makes understand the computer that value is an outpu
    credit_risk        = ctrl.Consequent(credit_risk_range, 'credit_risk')

    # fuzz.trimf(abc:[a,b,c]) a- triangle's left 0 point, b- triangle's top value, c- triangle's right 0 point
    income_stability['poor']      = fuzz.trimf(income_stability.universe, [0, 0, 30])
    income_stability['fair']      = fuzz.trimf(income_stability.universe, [20, 40, 60])
    income_stability['good']      = fuzz.trimf(income_stability.universe, [50, 70, 85])
    income_stability['excellent'] = fuzz.trimf(income_stability.universe, [75, 100, 100])

    debt_to_income['low']       = fuzz.trimf(debt_to_income.universe, [0, 0, 0.35])
    debt_to_income['moderate']  = fuzz.trimf(debt_to_income.universe, [0.25, 0.45, 0.60])
    debt_to_income['high']      = fuzz.trimf(debt_to_income.universe, [0.50, 0.70, 0.85])
    debt_to_income['very_high'] = fuzz.trimf(debt_to_income.universe, [0.75, 1.0, 1.0])

    payment_history['bad']       = fuzz.trimf(payment_history.universe, [0, 0, 35])
    payment_history['fair']      = fuzz.trimf(payment_history.universe, [25, 45, 65])
    payment_history['good']      = fuzz.trimf(payment_history.universe, [55, 72, 87])
    payment_history['excellent'] = fuzz.trimf(payment_history.universe, [78, 100, 100])

    employment_years['new']   = fuzz.trimf(employment_years.universe, [0, 0, 5])
    employment_years['short'] = fuzz.trimf(employment_years.universe, [3, 8, 14])
    employment_years['mid']   = fuzz.trimf(employment_years.universe, [10, 18, 26])
    employment_years['long']  = fuzz.trimf(employment_years.universe, [22, 40, 40])

    credit_utilization['low']      = fuzz.trimf(credit_utilization.universe, [0, 0, 0.35])
    credit_utilization['moderate'] = fuzz.trimf(credit_utilization.universe, [0.25, 0.50, 0.70])
    credit_utilization['high']     = fuzz.trimf(credit_utilization.universe, [0.60, 1.0, 1.0])

    assets_value['low']    = fuzz.trimf(assets_value.universe, [0, 0, 40])
    assets_value['medium'] = fuzz.trimf(assets_value.universe, [30, 55, 75])
    assets_value['high']   = fuzz.trimf(assets_value.universe, [65, 100, 100])

    credit_risk['very_low']  = fuzz.trimf(credit_risk.universe, [0, 0, 25])
    credit_risk['low']       = fuzz.trimf(credit_risk.universe, [15, 30, 45])
    credit_risk['medium']    = fuzz.trimf(credit_risk.universe, [35, 50, 65])
    credit_risk['high']      = fuzz.trimf(credit_risk.universe, [55, 72, 85])
    credit_risk['very_high'] = fuzz.trapmf(credit_risk.universe, [75, 90, 100, 100])

    rule_very_low1 = ctrl.Rule(income_stability['excellent']&
                               debt_to_income['low']&
                               payment_history['excellent']&
                               employment_years['long']&
                               credit_utilization['low']&
                               assets_value['high'],
                               credit_risk['very_low'])

    rule_very_low2 = ctrl.Rule(income_stability['excellent']&
                               debt_to_income['low']&
                               payment_history['excellent']&
                               employment_years['mid']&
                               credit_utilization['low']&
                               assets_value['medium'],
                               credit_risk['very_low'])

    rule_very_low3 = ctrl.Rule(income_stability['good']&
                               debt_to_income['low']&
                               payment_history['excellent']&
                               employment_years['long']&
                               credit_utilization['low']&
                               assets_value['high'],
                               credit_risk['very_low'])

    rule_very_low4 = ctrl.Rule(income_stability['excellent']&
                               debt_to_income['low']&
                               payment_history['good']&
                               employment_years['long']&
                               credit_utilization['low']&
                               assets_value['high'],
                               credit_risk['very_low'])

    rule_very_low5 = ctrl.Rule(income_stability['excellent']&
                               debt_to_income['moderate']&
                               payment_history['excellent']&
                               employment_years['long']&
                               credit_utilization['low']&
                               assets_value['high'],
                               credit_risk['very_low'])

    rule_very_low6 = ctrl.Rule(income_stability['good']&
                               debt_to_income['low']&
                               payment_history['good']&
                               employment_years['long']&
                               credit_utilization['low']&
                               assets_value['high'],
                               credit_risk['very_low'])

    rule_low1 = ctrl.Rule(income_stability['good']&
                          debt_to_income['low']&
                          payment_history['good']&
                          employment_years['mid']&
                          credit_utilization['low']&
                          assets_value['medium'],
                          credit_risk['low'])

    rule_low2 = ctrl.Rule(income_stability['good']&
                          debt_to_income['moderate']&
                          payment_history['good']&
                          employment_years['mid']&
                          credit_utilization['low']&
                          assets_value['medium'],
                          credit_risk['low'])

    rule_low3 = ctrl.Rule(income_stability['excellent']&
                          debt_to_income['moderate']&
                          payment_history['good']&
                          employment_years['short']&
                          credit_utilization['moderate']&
                          assets_value['medium'],
                          credit_risk['low'])

    rule_low4 = ctrl.Rule(income_stability['fair']&
                          debt_to_income['low']&
                          payment_history['excellent']&
                          employment_years['long']&
                          credit_utilization['low']&
                          assets_value['high'],
                          credit_risk['low'])

    rule_low5 = ctrl.Rule(income_stability['good']&
                          debt_to_income['low']&
                          payment_history['excellent']&
                          employment_years['short']&
                          credit_utilization['low']&
                          assets_value['medium'],
                          credit_risk['low'])

    rule_low6 = ctrl.Rule(income_stability['excellent']&
                          debt_to_income['moderate']&
                          payment_history['fair']&
                          employment_years['long']&
                          credit_utilization['moderate']&
                          assets_value['high'],
                          credit_risk['low'])

    rule_medium1 = ctrl.Rule(income_stability['fair']&
                             debt_to_income['moderate']&
                             payment_history['fair']&
                             employment_years['mid']&
                             credit_utilization['moderate']&
                             assets_value['medium'],
                             credit_risk['medium'])

    rule_medium2 = ctrl.Rule(income_stability['good']&
                             debt_to_income['moderate']&
                             payment_history['fair']&
                             employment_years['short']&
                             credit_utilization['moderate']&
                             assets_value['low'],
                             credit_risk['medium'])

    rule_medium3 = ctrl.Rule(income_stability['fair']&
                             debt_to_income['high']&
                             payment_history['good']&
                             employment_years['mid']&
                             credit_utilization['low']&
                             assets_value['medium'],
                             credit_risk['medium'])

    rule_medium4 = ctrl.Rule(income_stability['fair']&
                             debt_to_income['moderate']&
                             payment_history['good']&
                             employment_years['short']&
                             credit_utilization['moderate']&
                             assets_value['medium'],
                             credit_risk['medium'])

    rule_medium5 = ctrl.Rule(income_stability['poor']&
                             debt_to_income['low']&
                             payment_history['excellent']&
                             employment_years['long']&
                             credit_utilization['low']&
                             assets_value['high'],
                             credit_risk['medium'])

    rule_medium6 = ctrl.Rule(income_stability['good']&
                             debt_to_income['high']&
                             payment_history['fair']&
                             employment_years['mid']&
                             credit_utilization['moderate']&
                             assets_value['medium'],
                             credit_risk['medium'])

    rule_high1 = ctrl.Rule(income_stability['poor']&
                           debt_to_income['high']&
                           payment_history['fair']&
                           employment_years['short']&
                           credit_utilization['high']&
                           assets_value['low'],
                           credit_risk['high'])

    rule_high2 = ctrl.Rule(income_stability['fair']&
                           debt_to_income['high']&
                           payment_history['bad']&
                           employment_years['short']&
                           credit_utilization['high']&
                           assets_value['low'],
                           credit_risk['high'])

    rule_high3 = ctrl.Rule(income_stability['poor']&
                           debt_to_income['moderate']&
                           payment_history['bad']&
                           employment_years['new']&
                           credit_utilization['moderate']&
                           assets_value['low'],
                           credit_risk['high'])

    rule_high4 = ctrl.Rule(income_stability['fair']&
                           debt_to_income['very_high']&
                           payment_history['fair']&
                           employment_years['short']&
                           credit_utilization['high']&
                           assets_value['low'],
                           credit_risk['high'])

    rule_high5 = ctrl.Rule(income_stability['poor']&
                           debt_to_income['high']&
                           payment_history['fair']&
                           employment_years['new']&
                           credit_utilization['high']&
                           assets_value['medium'],
                           credit_risk['high'])

    rule_high6 = ctrl.Rule(income_stability['fair']&
                           debt_to_income['high']&
                           payment_history['bad']&
                           employment_years['mid']&
                           credit_utilization['high']&
                           assets_value['low'],
                           credit_risk['high'])

    rule_very_high1 = ctrl.Rule(income_stability['poor']&
                                debt_to_income['very_high']&
                                payment_history['bad']&
                                employment_years['new']&
                                credit_utilization['high']&
                                assets_value['low'],
                                credit_risk['very_high'])

    rule_very_high2 = ctrl.Rule(income_stability['poor']&
                                debt_to_income['very_high']&
                                payment_history['bad']&
                                employment_years['short']&
                                credit_utilization['high']&
                                assets_value['low'],
                                credit_risk['very_high'])

    rule_very_high3 = ctrl.Rule(income_stability['poor']&
                                debt_to_income['high']&
                                payment_history['bad']&
                                employment_years['new']&
                                credit_utilization['high']&
                                assets_value['low'],
                                credit_risk['very_high'])

    rule_very_high4 = ctrl.Rule(income_stability['fair']&
                                debt_to_income['very_high']&
                                payment_history['bad']&
                                employment_years['new']&
                                credit_utilization['high']&
                                assets_value['low'],
                                credit_risk['very_high'])

    rule_very_high5 = ctrl.Rule(income_stability['poor']&
                                debt_to_income['very_high']&
                                payment_history['fair']&
                                employment_years['new']&
                                credit_utilization['high']&
                                assets_value['low'],
                                credit_risk['very_high'])

    rule_very_high6 = ctrl.Rule(income_stability['poor']&
                                debt_to_income['very_high']&
                                payment_history['bad']&
                                employment_years['new']&
                                credit_utilization['moderate']&
                                assets_value['low'],
                                credit_risk['very_high'])

    all_rules = [rule_very_low1,rule_very_low2,rule_very_low3,rule_very_low4,rule_very_low5,rule_very_low6,
                 rule_low1,rule_low2,rule_low3,rule_low4,rule_low5,rule_low6,
                 rule_medium1,rule_medium2,rule_medium3,rule_medium4,rule_medium5,rule_medium6,
                 rule_high1,rule_high2,rule_high3,rule_high4,rule_high5,rule_high6,
                 rule_very_high1,rule_very_high2,rule_very_high3,rule_very_high4,rule_very_high5,rule_very_high6]

    # an object created and identified the motor
    credit_system = ctrl.ControlSystem(all_rules)

    # one more object created, it is ready to start the motor
    return ctrl.ControlSystemSimulation(credit_system)

