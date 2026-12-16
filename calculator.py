# Vehicle information
vehicleName = ""
msrp = 0
discount = 0

# Least terms
taxRate = 0
leaseTerm = 0
annualMiles = 0
residualValue = 0

# Upfront fees
titleLicenseDocFee = 0
securityDeposit = 0
acquisitionFee = 0
otherDownFees = 0

# Return fees
dispositionFee = 0
otherReturnFees = 0

# Payment information
downPayment = 0
monthlyPayment = 0
moneyFactor = 0


## CALCULATED VALUES ##
residualPercentage
negotiatedPrice = 0
tax = 0
tlFees = 0
priceWithFees = 0
netCapitalizedCost = 0
remainingDepreciationAfterDown = 0
remainingDepreciationPerMonth = 0
returnFees = 0
totalFees = 0
moneyFactor = 0
leaseRate = 0
totalMonthlyPayments = 0
totalFinanceCost = 0
totalLeaseCost = 0


def calculate_items():
    residualPercentage = residualValue / msrp * 100, 2

    negotiatedPrice = msrp - discount
    tax = negotiatedPrice * taxRate
    tlFees = titleLicenseDocFee + securityDeposit + acquisitionFee + otherDownFees

    netCapitalizedCost = negotiatedPrice + tax + tlFees

    priceWithFees = negotiatedPrice + tax + tlFees

    depreciation = priceWithFees - residualValue

    remainingDepreciationAfterDown = depreciation - downPayment
    remainingDepreciationPerMonth = remainingDepreciationAfterDown / leaseTerm

    returnFees = dispositionFee + otherReturnFees
    totalFees = tlFees + returnFees

    moneyFactor = (monthlyPayment - remainingDepreciationPerMonth) / netCapitalizedCost + residualValue
    leaseRate = moneyFactor * 24

    totalMonthlyPayments = leaseTerm * monthlyPayment
    totalFinanceCost = totalMonthlyPayments - remainingDepreciationAfterDown
    totalLeaseCost = downPayment + totalMonthlyPayments + returnFees
