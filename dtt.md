
# Decision Table Testing

## User Story 1
As a Administrator,<br> 
I want to be able to trigger one loan application process via a "Go" button (action "Process Loan Applications"),<br> 
so that the system automatically issues a decision compliant with the one of the business rules.<br>
<br>Decision has info about:
* Status
* Risk Level
* Approval amount
* Rejection reason
* Processed by
* Processing notes
* Market interest rate
* Economic stress indicator
* Info about Created, Updated, Processed 

In this task I concentrate on Status and Approval amount.



### Excellent Credit, Low Amount
#### Decision Table


| CONDITIONS                      | RULE 1                      | RULE 2                      | RULE 3                      | RULE 4                      | RULE 5                      |
|---------------------------------|-----------------------------|-----------------------------|-----------------------------|:----------------------------|:----------------------------|
| Credit Score                    | ≥ 750                       | ≥ 750                       | ≥ 750                       | ≥ 750                       | ≥ 750                       |
| Loan Amount <br/>($, thousands) | ≤ 100                       | ≤ 100                       | ≤ 100                       | ≤ 100                       | ≤ 100                       |
| Employ. Years                   | ≥ 2                         |                             |                             |                             |                             |
| Debt Ratio (%)                  | < 30                        |                             |                             |                             |                             |
| Collateral Val (%)              |                             | ≥ 80                        | ≥ 80                        | ≥ 80                        | < 80                        |
| Prev Loans                      |                             | 0                           | ≥ 1                         | ≥ 1                         |                             |
| Prev Defaults                   |                             | 0                           | 0                           | ≥ 1                         |                             |
| Condition Logic                 |                             | If Employ < 2 OR Debt ≥ 30% | If Employ < 2 OR Debt ≥ 30% | If Employ < 2 OR Debt ≥ 30% | If Employ < 2 OR Debt ≥ 30% |
|                                 |                             |                             |                             |                             |                             |
| **ACTION**                      | **STATUS**                  | **STATUS**                  | **STATUS**                  | **STATUS**                  | **STATUS**                  |
| Click "Go"                      | Auto Approved (full amount) | Approved (full amount)      | Approved (95% amount)       | Manual review               | Manual review               |

#### Tests
| Test ID | Credit Score | Loan Amount | Employment | Debt Ratio | Collateral | Previous Loans | Prev Defaults | Expected Result             |
|---------|--------------|-------------|------------|------------|------------|----------------|---------------|-----------------------------|
| TC01    | 750          | 100,000     | 2 years    | 29%        | 0%         | 0              | 0             | Auto Approved (full amount) |
| TC02    | 850          | 100,000     | 1 years    | 29%        | 80%        | 0              | 0             | Approved (full amount)      |
| TC03    | 750          | 100,000     | 2 years    | 30%        | 80%        | 0              | 0             | Approved (full amount)      |
| TC04    | 750          | 100,000     | 0 years    | 100%       | 80%        | 0              | 0             | Approved (full amount)      |
| TC05    | 850          | 100,000     | 1 years    | 29%        | 100%       | 1              | 0             | Approved (95% amount)       |
| TC06    | 750          | 100,000     | 2 years    | 30%        | 100%       | 1              | 1             | Manual review               |
| TC07    | 850          | 99,000      | 2 years    | 29%        | 79%        | 1              | 1             | Auto Approved (full amount) |
| TC08    | 750          | 5,000       | 0 years    | 29%        | 79%        | 5              | 5             | Manual review               |
| TC09    | 850          | 1,000       | 5 years    | 30%        | 79%        | 2              | 2             | Manual review               |
| TC10    | 850          | 1,000       | 0 years    | 10%        | 79%        | 2              | 2             | Manual review               |
<br>

### Excellent Credit, High Amount
#### Decision Table

| CONDITIONS                       | RULE 1                 | RULE 2                          | RULE 3        |
|----------------------------------|------------------------|---------------------------------|:--------------|
| Credit Score                     | ≥ 750                  | ≥ 750                           | ≥ 750         |
| Loan Amount <br/> ($, thousands) | > 100 and < 500        | > 100 and < 500                 | ≥ 500         |
| Employ. Years                    | ≥ 5                    | ≥ 5                             |               |
| Debt Ratio (%)                   | < 25                   |                                 |               |
| Collateral Val (%)               | ≥ 110                  |                                 |               |
| Prev Loans                       |                        |                                 |               |
| Prev Defaults                    |                        |                                 |               |
| Condition Logic                  |                        | If Debt < 25% OR Col Val < 110% |               |
|                                  |                        |                                 |               |
| **ACTION**                       | **STATUS**             | **STATUS**                      | **STATUS**    |
| Click "Go"                       | Approved (full amount) | Manual review                   | Manual review |

#### Tests
| Test ID | Credit Score | Loan Amount | Employment | Debt Ratio | Collateral | Previous Loans | Prev Defaults | Expected Result        |
|---------|--------------|-------------|------------|------------|------------|----------------|---------------|------------------------|
| TC01    | 750          | 100,001     | 5 years    | 24%        | 110%       | 0              | 0             | Approved (full amount) |
| TC02    | 750          | 499,999     | 5 years    | 24%        | 110%       | 10             | 10            | Approved (full amount) |
| TC03    | 850          | 499,999     | 5 years    | 24%        | 110%       | 10             | 1             | Approved (full amount) |
| TC04    | 750          | 400,000     | 7 years    | 28%        | 109%       | 0              | 0             | Manual Review          |
| TC05    | 750          | 250,000     | 5 years    | 25%        | 115%       | 5              | 5             | Manual Review          |
| TC06    | 850          | 250,000     | 5 years    | 25%        | 109%       | 0              | 0             | Manual Review          |
| TC07    | 750          | 500,000     | 5 years    | 20%        | 115%       | 5              | 5             | Manual Review          |
| TC08    | 750          | 100,001     | 4 years    | 20%        | 115%       | 2              | 2             | Manual Review          |


<br>


### Good Credit
#### Decision Table

| CONDITIONS                       | RULE 1                | RULE 2                | RULE 3        |
|----------------------------------|-----------------------|:----------------------|:--------------|
| Credit Score                     | 650-749               | 650-749               | 650-749       |
| Loan Amount <br/> ($, thousands) | ≤ 50                  | ≤ 50                  | > 50          |
| Employ. Years                    | ≥ 2                   |                       |               |
| Debt Ratio (%)                   | < 40                  |                       |               |
| Collateral Val (%)               |                       | ≥ 100                 |               |
| Prev Loans                       | 0                     |                       |               |
| Prev Defaults                    | 0                     | ≤ 1                   |               |
| Condition Logic                  |                       |                       |               |
|                                  |                       |                       |               |
| **ACTION**                       | **STATUS**            | **STATUS**            | **STATUS**    |
| Click "Go"                       | Approved (90% amount) | Approved (70% amount) | Manual review |

#### Tests
| Test ID | Credit Score | Loan Amount | Employment | Debt Ratio | Collateral | Previous Loans | Prev Defaults | Expected Result       |
|---------|--------------|-------------|------------|------------|------------|----------------|---------------|-----------------------|
| TC01    | 650          | 50,000      | 2 years    | 39%        | 0%         | 0              | 0             | Approved (90% amount) |
| TC02    | 749          | 50,000      | 2 years    | 39%        | 0%         | 0              | 0             | Approved (90% amount) |
| TC03    | 650          | 50,000      | 2 years    | 39%        | 0%         | 1              | 0             | Rejected              |
| TC04    | 749          | 50,000      | 2 years    | 39%        | 0%         | 0              | 1             | Rejected              |
| TC05    | 650          | 50,000      | 2 years    | 40%        | 0%         | 0              | 0             | Rejected              |
| TC06    | 749          | 50,000      | 1 years    | 39%        | 0%         | 0              | 0             | Rejected              |
| TC07    | 650          | 50,000      | 1 years    | 39%        | 100%       | 0              | 1             | Approved (70% amount) |
| TC08    | 749          | 50,000      | 1 years    | 39%        | 100%       | 0              | 0             | Approved (70% amount) |
| TC09    | 650          | 50,000      | 1 years    | 39%        | 100%       | 0              | 2             | Rejected              |
| TC10    | 749          | 50,000      | 1 years    | 39%        | 100%       | 10             | 1             | Approved (70% amount) |
| TC11    | 650          | 50,000      | 1 years    | 39%        | 100%       | 0              | 1             | Approved (70% amount) |
| TC12    | 749          | 50,000      | 10 years   | 40%        | 100%       | 0              | 1             | Approved (70% amount) |
| TC13    | 650          | 50,001      | 10 years   | 39%        | 100%       | 0              | 0             | Manual review         |
<br>


### Fair and Poor Credit
#### Decision Table
| CONDITIONS                         | RULE 1                | RULE 2        |
|------------------------------------|-----------------------|:--------------|
| Credit Score                       | 580-649               | < 580         |
| Loan Amount <br/> ($, thousands)   | ≤ 25                  | ≤ 10          |
| Employ. Years                      | ≥ 3                   | ≥ 10          |
| Debt Ratio (%)                     | < 35                  |               |
| Collateral Val (%)                 | ≥ 200                 | ≥ 300         |
| Prev Loans                         |                       |               |
| Prev Defaults                      |                       |               |
| Annual Income <br/> ($, thousands) |                       | ≥ 80          |
| Condition Logic                    |                       |               |
|                                    |                       |               |
| **ACTION**                         | **STATUS**            | **STATUS**    |
| Click "Go"                         | Approved (50% amount) | Manual review |

#### Tests
| Test ID | Credit Score | Loan Amount | Employment | Debt Ratio | Collateral | Previous Loans | Prev Defaults | Annual Income | Expected Result       |
|---------|--------------|-------------|------------|------------|------------|----------------|---------------|:--------------|-----------------------|
| TC01    | 580          | 25,000      | 3 years    | 34%        | 200%       | 0              | 0             | 80,000        | Approved (50% amount) |
| TC02    | 649          | 25,000      | 2 years    | 34%        | 200%       | 0              | 0             |               | Rejected              |
| TC03    | 580          | 25,000      | 3 years    | 35%        | 200%       | 0              | 0             | 80,000        | Rejected              |
| TC04    | 649          | 25,000      | 3 years    | 34%        | 199%       | 0              | 0             | 80,000        | Rejected              |
| TC05    | 580          | 25,001      | 3 years    | 34%        | 200%       | 0              | 0             |               | Rejected              |
| TC06    | 579          | 10,001      | 10 years   | 34%        | 300%       | 0              | 0             | 80,000        | Rejected              |
| TC07    | 579          | 10,000      | 9 years    | 34%        | 300%       | 0              | 0             | 80,000        | Rejected              |
| TC08    | 579          | 10,000      | 10 years   | 34%        | 299%       | 0              | 0             | 80,000        | Rejected              |
| TC09    | 579          | 10,000      | 10 years   | 34%        | 300%       | 0              | 0             | 79,999        | Rejected              |
| TC10    | 579          | 10,000      | 10 years   | 50%        | 300%       | 10             | 10            | 80,000        | Manual review         |
<br>

## User Story 2
As a Administrator,<br> 
I want to be able to trigger the loan application process (fore several or all rows) via a "Go" button (action "Process Loan Applications"),<br> 
so that the system automatically issues a decision compliant with the one of the business rules.<br>

#### Tests
| Test ID | Scenario                      | Expected Result         |
|---------|-------------------------------|-------------------------|
| TC01    | Select all (100) applications | All processed           |
| TC02    | No applications selected      | System displays warning |
| TC03    | Select one without action     | System displays warning |

<br>
