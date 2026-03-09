Feature: Zenclass Login Validation
@login
Scenario: Validate username textbox
    Given user is on login page
    Then username textbox should be visible

@login
Scenario: Validate password textbox
    Given user is on login page
    Then password textbox should be visible

@login
Scenario: Validate login button
    Given user is on login page
    Then submit button should be visible

@login
Scenario: Login with valid credentials
    Given user is on login page
    When user enters valid username and password
    And user clicks login button
    Then user should login successfully

@login
Scenario: Login with invalid credentials
    Given user is on login page
    When user enters invalid username and password
    And user clicks login button
    Then login should fail

@login
Scenario: Logout functionality
    Given user logged in with valid credentials
    When user clicks logout
    Then user should be redirected to login page