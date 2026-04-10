'use client';

import React, { useEffect } from 'react';
import { useLanguageStore } from '@/lib/store';
import '@/styles/globals.css';

/**
 * Root layout component
 * Sets up theme provider, language support, and RTL
 */
export default function RootLayout({ children }: { children: React.ReactNode }) {
  const { language, setLanguage } = useLanguageStore();

  useEffect(() => {
    // Initialize language from localStorage or browser settings
    const savedLanguage = localStorage.getItem('language') as 'en' | 'ar' | null;
    if (savedLanguage) {
      setLanguage(savedLanguage);
    } else {
      setLanguage('en');
    }
  }, [setLanguage]);

  return (
    <html lang={language} dir={language === 'ar' ? 'rtl' : 'ltr'}>
      <head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <title>University Admissions Platform</title>
      </head>
      <body>
        <div id="root">{children}</div>
      </body>
    </html>
  );
}
