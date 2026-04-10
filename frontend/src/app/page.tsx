'use client';

import React from 'react';

/**
 * Home page
 * Hero section with CTA buttons, featured universities, testimonials
 */
export default function Home() {
  return (
    <main className="min-h-screen">
      {/* Hero Section */}
      <section className="relative overflow-hidden bg-gradient-to-r from-blue-600 to-blue-800 py-20">
        <div className="container mx-auto text-center">
          <h1 className="mb-4 text-5xl font-bold text-white">Welcome to University Admissions</h1>
          <p className="mb-8 text-xl text-blue-100">
            Discover your perfect university and apply with confidence
          </p>
          <div className="flex justify-center gap-4">
            <button className="rounded-lg bg-white px-8 py-3 font-semibold text-blue-600 hover:bg-gray-100">
              Explore Universities
            </button>
            <button className="rounded-lg border-2 border-white px-8 py-3 font-semibold text-white hover:bg-blue-700">
              Apply Now
            </button>
          </div>
        </div>
      </section>

      {/* Featured Universities Section */}
      <section className="py-16">
        <div className="container mx-auto">
          <h2 className="mb-12 text-center text-4xl font-bold">Featured Universities</h2>
          <div className="grid auto-rows-max grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
            {[1, 2, 3].map((i) => (
              <div key={i} className="overflow-hidden rounded-lg border shadow-lg hover:shadow-xl">
                <div className="h-48 bg-gray-200"></div>
                <div className="p-4">
                  <h3 className="mb-2 text-xl font-semibold">University {i}</h3>
                  <p className="text-gray-600">Premium education in a modern setting</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Call to Action */}
      <section className="bg-gray-100 py-16">
        <div className="container mx-auto text-center">
          <h2 className="mb-4 text-3xl font-bold">Ready to Start Your Journey?</h2>
          <p className="mb-8 text-lg text-gray-600">
            Join thousands of students applying to their dream universities
          </p>
          <button className="rounded-lg bg-blue-600 px-8 py-3 font-semibold text-white hover:bg-blue-700">
            Get Started Today
          </button>
        </div>
      </section>
    </main>
  );
}
