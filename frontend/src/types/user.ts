export interface User {
  name: string
  email: string
  isAdmin: boolean
  // Ids of the groups of Muffin the person is in (their parents included) - never read from the Keycloak token.
  groups: string[]
}
