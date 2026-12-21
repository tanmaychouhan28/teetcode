import React from 'react';

interface CompanyLogoProps {
  company: string;
  size?: number;
  className?: string;
}

export const CompanyLogoPaths: React.FC<{ company: string }> = ({ company }) => {
  switch (company) {
    case 'Amazon':
      return (
        <g>
          <path
            d="M9.4 8.2C9.4 6.8 10.6 5.9 12.2 5.9C13.8 5.9 14.9 6.8 14.9 8.4V12.7M14.9 9.7C13.9 9.2 12.4 9.1 11.1 9.4C9.6 9.8 8.9 10.6 8.9 11.5C8.9 12.5 9.8 13.2 11.2 13.2C12.7 13.2 14.1 12.4 14.9 11.3"
            stroke="#FFFFFF"
            strokeWidth="1.9"
            strokeLinecap="round"
            strokeLinejoin="round"
            fill="none"
          />
          <path
            d="M3.8 16.3C8.5 19.7 14.9 19.7 19.6 16.1"
            stroke="#FFA116"
            strokeWidth="2.1"
            strokeLinecap="round"
            fill="none"
          />
          <path
            d="M17.2 15.1L20.4 15.5L19.4 18.5"
            stroke="#FFA116"
            strokeWidth="1.9"
            strokeLinecap="round"
            strokeLinejoin="round"
            fill="none"
          />
        </g>
      );
    case 'Microsoft':
      return (
        <g>
          <rect x="3" y="3" width="8.3" height="8.3" rx="0.8" fill="#F25022" />
          <rect x="12.7" y="3" width="8.3" height="8.3" rx="0.8" fill="#7FBA00" />
          <rect x="3" y="12.7" width="8.3" height="8.3" rx="0.8" fill="#00A4EF" />
          <rect x="12.7" y="12.7" width="8.3" height="8.3" rx="0.8" fill="#FFB900" />
        </g>
      );
    case 'Google':
      return (
        <g>
          <path
            d="M21.6 12.23c0-.71-.06-1.4-.18-2.05H12v3.87h5.38a4.6 4.6 0 0 1-2 3.02v2.5h3.23c1.89-1.74 2.99-4.3 2.99-7.34z"
            fill="#4285F4"
          />
          <path
            d="M12 22c2.7 0 4.96-.9 6.62-2.42l-3.23-2.51c-.9.6-2.04.96-3.39.96-2.6 0-4.81-1.76-5.6-4.12H3.06v2.59A10 10 0 0 0 12 22z"
            fill="#34A853"
          />
          <path
            d="M6.4 13.91A6 6 0 0 1 6.08 12c0-.66.11-1.31.32-1.91V7.5H3.06A10 10 0 0 0 2 12c0 1.61.39 3.14 1.06 4.5l3.34-2.59z"
            fill="#FBBC05"
          />
          <path
            d="M12 5.97c1.47 0 2.79.5 3.83 1.5l2.87-2.87C16.95 2.99 14.7 2 12 2A10 10 0 0 0 3.06 7.5l3.34 2.59c.79-2.36 3-4.12 5.6-4.12z"
            fill="#EA4335"
          />
        </g>
      );
    case 'Atlassian':
      return (
        <g>
          <path
            d="M7.1 11.4c-.4-.5-1.1-.4-1.4.2L2.2 18.6c-.3.6.1 1.4.8 1.4h5.3c.4 0 .8-.2 1-.6.9-2 .4-5.7-2.2-8z"
            fill="#2684FF"
          />
          <path
            d="M12.6 3.5c-1.4 2.2-1.6 5.2-.3 8.1l3.1 6.8c.2.4.6.6 1 .6h4.6c.7 0 1.1-.7.8-1.4L13.9 3.5c-.3-.6-1-.6-1.3 0z"
            fill="#38BDF8"
          />
        </g>
      );
    case 'Goldman Sachs':
      return (
        <g>
          <rect
            x="2.5"
            y="2.5"
            width="19"
            height="19"
            rx="2.5"
            fill="#EAB308"
            fillOpacity="0.16"
            stroke="#FACC15"
            strokeWidth="1.6"
          />
          <text
            x="12"
            y="15.3"
            textAnchor="middle"
            fill="#FACC15"
            fontSize="9.8"
            fontFamily="Georgia, serif"
            fontWeight="700"
            letterSpacing="-0.4"
          >
            GS
          </text>
        </g>
      );
    case 'Adobe':
      return (
        <g>
          <polygon points="14.5,3 22,3 22,21" fill="#EF4444" />
          <polygon points="9.5,3 2,3 2,21" fill="#EF4444" />
          <polygon points="12,9.8 16.4,21 13.3,21 12,17.4 9,17.4" fill="#EF4444" />
        </g>
      );
    default:
      return (
        <circle cx="12" cy="12" r="8" fill="#71717A" />
      );
  }
};

export const CompanyLogo: React.FC<CompanyLogoProps> = ({ company, size = 20, className = '' }) => (
  <svg
    width={size}
    height={size}
    viewBox="0 0 24 24"
    className={className}
    aria-hidden="true"
  >
    <CompanyLogoPaths company={company} />
  </svg>
);
