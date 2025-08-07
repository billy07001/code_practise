describe('Login Page UI Test', () => {
  beforeEach(() => {
    cy.visit('http://127.0.0.1:5500/login.html'); // 假設你用 VSCode Live Server 開啟
  });

  it('should show success when credentials are correct', () => {
    cy.get('#username').type('admin');
    cy.get('#password').type('1234');
    cy.get('button').click();
    cy.get('#message').should('contain', 'Login success');
  });

  it('should show failure when credentials are wrong', () => {
    cy.get('#username').type('user');
    cy.get('#password').type('wrong');
    cy.get('button').click();
    cy.get('#message').should('contain', 'Login failed');
  });
});
