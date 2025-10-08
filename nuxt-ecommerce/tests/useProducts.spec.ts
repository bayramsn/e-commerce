import { describe, expect, it } from 'vitest'
import { normalizeListResponse, type PaginatedResponse } from '../composables/useProducts'

describe('normalizeListResponse', () => {
  it('returns the array as-is when payload is already a list', () => {
    const products = [{ id: 1 }, { id: 2 }]
    expect(normalizeListResponse(products)).toEqual(products)
  })

  it('unwraps paginated responses to their results array', () => {
    const paginated: PaginatedResponse<{ id: number }> = {
      count: 2,
      next: null,
      previous: null,
      results: [{ id: 1 }, { id: 2 }]
    }
    expect(normalizeListResponse(paginated)).toEqual(paginated.results)
  })

  it('returns an empty array when payload is nullish', () => {
    expect(normalizeListResponse(null)).toEqual([])
    expect(normalizeListResponse(undefined)).toEqual([])
  })
})
