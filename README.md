# 🏥 Medical Booking System - Streamlit Application

A comprehensive medical appointment booking system built with Streamlit and Google BigQuery, featuring specialist profiles, analytics dashboard, and intelligent booking management.

## 🌟 Features

### 📅 **Smart Booking System**
- **Individual specialist filtering** - No double-booking at specialist level
- **3-booking limit per person** - Email/phone verification system
- **Step-by-step booking process** with beautiful UI
- **Real-time availability checking**
- **Automatic specialist preselection** from specialists page

### 👩‍⚕️ **Specialists Directory**
- **Browse all medical professionals** with ratings and specialties
- **Advanced search and filtering** by name and medical specialty
- **Direct booking integration** - One-click specialist selection
- **Visual specialty indicators** with emojis and icons
- **Download specialist lists** as CSV

### 📊 **Analytics Dashboard**
- **Professional authentication system** with secure login/registration
- **Interactive charts** with smart color schemes (red for lowest, green for highest)
- **Revenue analysis** with trend visualization
- **Specialist performance metrics**
- **Time slot optimization insights**
- **Key performance indicators** dashboard

### 🎨 **Modern UI/UX**
- **Consistent navigation** with icons and descriptions
- **Beautiful gradient styling** throughout the application
- **Professional medical theme** with responsive design
- **Enhanced user feedback** and confirmation systems
- **Mobile-friendly interface**

## 🚀 Technology Stack

- **Frontend**: Streamlit 1.49.1
- **Backend**: Google Cloud BigQuery 3.37.0
- **Database**: BigQuery with medical facility schema
- **Authentication**: Secure password hashing with session management
- **Visualization**: Plotly Express for interactive charts
- **Python**: 3.13.5 with comprehensive package ecosystem

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- Google Cloud Project with BigQuery enabled
- Service account credentials (JSON file)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/Kholekile2/Streamlit-Data-Exploration.git
   cd Streamlit-Data-Exploration
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Google Cloud Credentials**
   - Place your service account JSON file in the `Medical Proffesionals/` directory
   - Update the credential file path in all Python files if needed

4. **Set up BigQuery Database**
   - Create a BigQuery dataset: `MedicalFacilityBookingSystem`
   - Import the provided CSV files to create tables:
     - `SpecialistsTable`
     - `ClientsTable` 
     - `BookingsTable`
     - `DatesTable`
     - `TimeslotsTable`
     - `AdminUsersTable`

5. **Run the application**
   ```bash
   cd "Medical Proffesionals"
   streamlit run Home.py
   ```

## 🏗️ Database Schema

### Core Tables
- **SpecialistsTable**: Medical professionals data with specialties and ratings
- **ClientsTable**: Patient information and contact details
- **BookingsTable**: Appointment records linking clients and specialists
- **DatesTable**: Date dimension table for scheduling
- **TimeslotsTable**: Available time slots for appointments
- **AdminUsersTable**: Administrative user accounts with encrypted passwords

## 📱 Application Structure

```
Medical Proffesionals/
├── Home.py                     # Landing page with overview
├── pages/
│   ├── 1_Booking.py           # Appointment booking system
│   ├── 2_Admin.py             # Analytics dashboard
│   └── 3_Specialists_Profiles.py  # Specialist directory
├── bia712-470518-356a57810dfd.json  # Service account credentials
└── temp_files/                # Temporary data processing files
```

## 🎯 Key Functionalities

### Booking System
- **Smart availability filtering** per individual specialist
- **Booking limit enforcement** (3 bookings per person)
- **Comprehensive validation** and error handling
- **Beautiful step-by-step interface** with progress indicators

### Analytics Platform
- **Secure authentication** with modern UI
- **Interactive visualizations** with color-coded insights
- **Performance metrics** for specialists and revenue
- **Time slot optimization** analysis

### Specialist Management
- **Complete specialist directory** with search capabilities
- **Seamless booking integration** with one-click selection
- **Visual specialty identification** with icons
- **Export functionality** for specialist data

## 🔐 Security Features

- **Encrypted password storage** using SHA-256 hashing
- **Session-based authentication** for admin access
- **Secure BigQuery integration** with service account authentication
- **Input validation** and SQL injection prevention

## 📈 Analytics & Insights

The admin dashboard provides:
- **Booking trends** by specialist with performance indicators
- **Revenue analysis** with monthly trend visualization
- **Time slot utilization** patterns for optimization
- **Key metrics** including total bookings, revenue, and averages

## 🎨 UI/UX Highlights

- **Gradient backgrounds** and modern card-based layouts
- **Consistent color scheme** with medical blue theme
- **Professional typography** and spacing
- **Interactive elements** with hover effects and animations
- **Responsive design** for all screen sizes

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙋‍♂️ Support

For support and questions, please open an issue in the GitHub repository.

## 🔄 Recent Updates

- ✅ Added Specialists directory page with search and filtering
- ✅ Implemented one-click booking from specialist profiles
- ✅ Enhanced analytics dashboard with interactive charts
- ✅ Improved UI/UX with consistent navigation and modern styling
- ✅ Added comprehensive booking limit system
- ✅ Integrated smart color schemes for data visualization

---

**Built with ❤️ using Streamlit and Google BigQuery**