'use client';

import React, { useState } from 'react';

/**
 * Admin dashboard main page
 */
export default function AdminDashboard() {
  return (
    <main className="min-h-screen bg-gray-100">
      <div className="container mx-auto py-8">
        <h1 className="mb-8 text-3xl font-bold">Admin Dashboard</h1>

        {/* Stats Overview */}
        <div className="mb-8 grid grid-cols-1 gap-6 md:grid-cols-4">
          {[
            { label: 'Total Universities', value: '25' },
            { label: 'Total Programs', value: '156' },
            { label: 'New Applications', value: '42' },
            { label: 'Pending Reviews', value: '18' },
          ].map((stat, i) => (
            <div key={i} className="rounded-lg bg-white p-6 shadow">
              <p className="text-gray-600">{stat.label}</p>
              <p className="text-3xl font-bold text-blue-600">{stat.value}</p>
            </div>
          ))}
        </div>

        {/* Quick Actions */}
        <div className="mb-8 rounded-lg bg-white p-6 shadow">
          <h2 className="mb-4 text-xl font-bold">Quick Actions</h2>
          <div className="space-y-2">
            <a href="/admin/universities" className="block text-blue-600 hover:underline">
              Manage Universities
            </a>
            <a href="/admin/programs" className="block text-blue-600 hover:underline">
              Manage Programs
            </a>
            <a href="/admin/applicants" className="block text-blue-600 hover:underline">
              Review Applications
            </a>
            <a href="/admin/content" className="block text-blue-600 hover:underline">
              Manage Content
            </a>
          </div>
        </div>
      </div>
    </main>
  );
}
