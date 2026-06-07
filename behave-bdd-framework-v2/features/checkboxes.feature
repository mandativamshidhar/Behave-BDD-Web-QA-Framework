@checkboxes @smoke @regression
Feature: Checkbox Interactions
  As a user filling out forms
  I want to check and uncheck checkboxes
  So that I can select or deselect preferences

  Background:
    Given I am on the checkboxes page

  @positive
  Scenario: User can check an unchecked checkbox
    When I check checkbox number 1
    Then checkbox number 1 should be checked

  @positive
  Scenario: User can uncheck a checked checkbox
    Given checkbox number 2 is already checked
    When I uncheck checkbox number 2
    Then checkbox number 2 should not be checked

  @positive
  Scenario: Default state of checkboxes on page load
    Then checkbox number 1 should not be checked
    And checkbox number 2 should be checked
