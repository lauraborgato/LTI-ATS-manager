import { test, expect } from '@playwright/test'

// Helper: log in before tests that need auth
async function loginAsRecruiter(page: any) {
  await page.goto('/login')
  await page.getByLabel('Email').fill('recruiter@lti.com')
  await page.getByLabel('Password').fill('testpass123')
  await page.getByRole('button', { name: 'Sign in' }).click()
  await page.waitForURL('/dashboard')
}

test.describe('Candidates', () => {
  test.beforeEach(async ({ page }) => {
    await loginAsRecruiter(page)
  })

  test('can navigate to candidates list', async ({ page }) => {
    await page.goto('/candidates')
    await expect(page.getByRole('heading', { name: 'Candidates' })).toBeVisible()
  })
})
