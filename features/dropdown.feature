@dropdown @smoke @regression
Feature: Dropdown Selection
  As a user interacting with forms
  I want to select options from a dropdown
  So that I can provide input data

  Background:
    Given I am on the dropdown page

  @positive
  Scenario: User can select Option 1 from the dropdown
    When I select "Option 1" from the dropdown
    Then the selected dropdown value should be "Option 1"

  @positive
  Scenario: User can select Option 2 from the dropdown
    When I select "Option 2" from the dropdown
    Then the selected dropdown value should be "Option 2"
