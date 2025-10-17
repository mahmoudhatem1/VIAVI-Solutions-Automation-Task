Feature: PrestaShop end-to-end flow

  @e2e
  Scenario: Create account, search notebook, add to cart and verify in checkout
    Given I open the PrestaShop demo
    And I switch to the live shop iframe
    And I accept cookies if shown
    When I go to Sign in and open the register form
    And I register a new account with exactly two required checkboxes selected
    And I search for "notebook" and open the first product
    Then I should see the product image
    When I add the product to cart and proceed to cart/checkout
    Then the cart should contain at least one item
