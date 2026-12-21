# -*- coding: utf-8 -*-
"""Shared description of the two new Class 12 streams (Commerce, Arts). Used by extract_stream.py and build_stream.py."""
T = 'D:/Tuition/2026-27'
# subject tuple: (url slug, subject-PDF file name, source folder, display name, textbook line, language of the questions)
STREAMS = {
    'commerce': dict(
        key='commerce', label='Commerce', Label='Commerce', dir='12th-commerce',
        src=f'{T}/09 12th Commerce Board Papers/12th Commerce PYQ 2027 (ClassConnect)/Source files',
        pdfs=f'{T}/09 12th Commerce Board Papers/11. 12th Commerce Pyqs',
        book_pdf=f'{T}/09 12th Commerce Board Papers/11. 12th Commerce Pyqs/1. Book/ClassConnect - Std XII Commerce PYQ 2027 (E-Book).pdf',
        book_url='/12th-commerce-maharashtra-board-pyq-book', esc={'bk', 'econ', 'ocm', 'sp'}, suffix='class-12-commerce-pyq-2027',
        subjects=[
            ('book-keeping-and-accountancy', 'Book-keeping & Accountancy', 'bk', 'Book-keeping and Accountancy', 'Book-keeping and Accountancy', 'en'),
            ('economics', 'Economics', 'econ', 'Economics', 'Economics', 'en'),
            ('organisation-of-commerce-and-management', 'Organisation of Commerce & Management', 'ocm', 'Organisation of Commerce and Management', 'Organisation of Commerce and Management', 'en'),
            ('secretarial-practice', 'Secretarial Practice', 'sp', 'Secretarial Practice', 'Secretarial Practice', 'en'),
            ('mathematics-and-statistics', 'Maths & Statistics', 'maths', 'Mathematics and Statistics', 'Mathematics and Statistics (Commerce)', 'en'),
            ('english', 'English', 'english', 'English', 'English (Yuvakbharati)', 'en'),
            ('hindi', 'Hindi', 'hindi', 'Hindi', 'Hindi (Yuvakbharati)', 'hi'),
            ('marathi', 'Marathi', 'marathi', 'Marathi', 'Marathi (Yuvakbharati)', 'mr')]),
    'arts': dict(
        key='arts', label='Arts', Label='Arts', dir='12th-arts',
        src=f'{T}/10 12th Arts Board Papers/12th Arts PYQ 2027 (ClassConnect)/Source files',
        pdfs=f'{T}/12. 12th Arts Pyqs',
        book_pdf=f'{T}/12. 12th Arts Pyqs/1. Book/ClassConnect - Std XII Arts PYQ 2027 (E-Book).pdf',
        book_url='/12th-arts-maharashtra-board-pyq-book', esc={'history', 'polsci', 'geography', 'sociology', 'psychology', 'logic', 'philosophy', 'econ'}, suffix='class-12-arts-pyq-2027',
        subjects=[
            ('history', 'History', 'history', 'History', 'History', 'en'),
            ('political-science', 'Political Science', 'polsci', 'Political Science', 'Political Science', 'en'),
            ('geography', 'Geography', 'geography', 'Geography', 'Geography', 'en'),
            ('sociology', 'Sociology', 'sociology', 'Sociology', 'Sociology', 'en'),
            ('psychology', 'Psychology', 'psychology', 'Psychology', 'Psychology', 'en'),
            ('logic', 'Logic', 'logic', 'Logic', 'Logic', 'en'),
            ('philosophy', 'Philosophy', 'philosophy', 'Philosophy', 'Philosophy', 'en'),
            ('economics', 'Economics', 'econ', 'Economics', 'Economics', 'en'),
            ('english', 'English', 'english', 'English', 'English (Yuvakbharati)', 'en'),
            ('hindi', 'Hindi', 'hindi', 'Hindi', 'Hindi (Yuvakbharati)', 'hi'),
            ('marathi', 'Marathi', 'marathi', 'Marathi', 'Marathi (Yuvakbharati)', 'mr')]),
}
