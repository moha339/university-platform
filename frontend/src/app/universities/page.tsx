'use client';

import React from 'react';

/**
 * Universities listing page
 * List and filter universities
 */
export default function UniversitiesPage() {
  return (
    <main className="min-h-screen bg-gray-50 py-12">
      <div className="container mx-auto">
        <h1 className="mb-8 text-4xl font-bold">Browse Universities</h1>

        <div className="grid grid-cols-1 gap-8 lg:grid-cols-4">
          {/* Filters Sidebar */}
          <aside className="lg:col-span-1">
            <div className="rounded-lg bg-white p-6 shadow">
              <h2 className="mb-4 text-xl font-bold">Filters</h2>
              {/* Filter options to be implemented */}
              <p className="text-gray-500">Filtering options coming soon</p>
            </div>
          </aside>

          {/* Universities List */}
          <section className="lg:col-span-3">
            <div className="space-y-4">
              {[1, 2, 3, 4, 5, 6].map((i) => (
                <div key={i} className="flex gap-4 rounded-lg bg-white p-6 shadow hover:shadow-lg">
                  <div className="h-24 w-24 flex-shrink-0 bg-gray-200 rounded"></div>
                  <div className="flex-grow">
                    <h3 className="mb-2 text-xl font-semibold">University {i}</h3>
                    <p className="mb-2 text-gray-600">City, Country</p>
                    <p className="text-gray-700">Brief description of the university</p>
                  </div>
                  <button className="my-auto rounded-lg bg-blue-600 px-6 py-2 text-white hover:bg-blue-700">
                    View Details
                  </button>
                </div>
              ))}
            </div>
          </section>
        </div>
      </div>
    </main>
  );
}
