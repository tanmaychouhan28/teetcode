const SAVED_IDS_KEY = 'teetcode_saved_ids';
const ACTIVE_TOKEN_KEY = 'teetcode_token';
const LEGACY_TOKEN_KEY = 'dsa_coach_token';

export const idStore = {
  clearSavedIds(): void {
    try {
      localStorage.removeItem(SAVED_IDS_KEY);
    } catch {
      // Ignore storage errors
    }
  },

  getActiveToken(): string | null {
    return localStorage.getItem(ACTIVE_TOKEN_KEY) || localStorage.getItem(LEGACY_TOKEN_KEY);
  },

  setActiveToken(token: string): void {
    localStorage.setItem(ACTIVE_TOKEN_KEY, token);
  },

  clearActiveToken(): void {
    localStorage.removeItem(ACTIVE_TOKEN_KEY);
    localStorage.removeItem(LEGACY_TOKEN_KEY);
  },
};
