from AnalyticalSolutionVar1 import ASV1
from AnalyticalSolutionVar2 import ASV2
from DifferentialSolutionVar1 import DSV1
from DifferentialSolutionVar2 import DSV2
from FunctionsForNM import CompareFunctions as CF

if __name__ == '__main__':
    # ASV1.calculate()
    # ASV2.calculate()
    # DSV1.calculate()
    # DSV2.calculate()
    CF.make_IK_comp(tau=0.5, I_vals=[10, 20, 40, 80], K_vals=[10, 40, 160, 640], rad=2)