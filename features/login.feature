@login @smoke @regression
Feature: Login Functionality
  As a registered user
  I want to log into the application
  So that I can access the secure area

  Background:
    Given I am on the login page

  @positive @critical
  Scenario: Successful login with valid credentials
    When I enter username "tomsmith"
    And I enter password "SuperSecretPassword!"
    And I click the Login button
    Then I should be redirected to the secure area
    And I should see a success flash message
    And the logout button should be visible

  @negative
  Scenario: Login fails with incorrect password
    When I enter username "tomsmith"
    And I enter password "wrongpassword"
    And I click the Login button
    Then I should remain on the login page
    And I should see an error flash message

  @negative
  Scenario: Login fails with incorrect username
    When I enter username "invaliduser"
    And I enter password "SuperSecretPassword!"
    And I click the Login button
    Then I should remain on the login page
    And I should see an error flash message

  @negative
  Scenario: Login fails with empty credentials
    When I submit the login form with empty credentials
    Then I should remain on the login page
    And I should see an error flash message

  @positive @session
  Scenario: User can log out after successful login
    When I login with username "tomsmith" and password "SuperSecretPassword!"
    And I click the Logout button
    Then I should be redirected to the login page
    And I should see a success flash message
