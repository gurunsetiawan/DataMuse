import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_sample_creative_data():
    """Generate realistic sample data for creative analytics"""
    
    # Set random seed for reproducible data
    np.random.seed(42)
    random.seed(42)
    
    # Generate 90 days of data
    start_date = datetime.now() - timedelta(days=90)
    dates = [start_date + timedelta(days=i) for i in range(90)]
    
    data = []
    
    content_types = ['Photo', 'Video', 'Carousel', 'Story', 'Reel', 'IGTV']
    categories = ['Product', 'Behind-the-scenes', 'Educational', 'Entertainment', 'User-generated', 'Promotional']
    
    for i, date in enumerate(dates):
        # Generate 1-3 posts per day
        num_posts = random.choices([1, 2, 3], weights=[0.3, 0.5, 0.2])[0]
        
        for j in range(num_posts):
            # Base metrics with realistic distributions
            content_type = random.choice(content_types)
            category = random.choice(categories)
            
            # Different performance patterns for different content types
            if content_type == 'Video':
                base_engagement = random.randint(800, 2500)
                base_reach = random.randint(5000, 15000)
            elif content_type == 'Reel':
                base_engagement = random.randint(1200, 3500)
                base_reach = random.randint(8000, 25000)
            elif content_type == 'Photo':
                base_engagement = random.randint(400, 1500)
                base_reach = random.randint(3000, 10000)
            else:
                base_engagement = random.randint(300, 1200)
                base_reach = random.randint(2500, 8000)
            
            # Add time-based variations
            hour = random.randint(8, 22)  # Post between 8 AM and 10 PM
            
            # Better performance on weekends and peak hours
            day_of_week = date.weekday()
            time_multiplier = 1.0
            
            if day_of_week >= 5:  # Weekend
                time_multiplier *= 1.3
            
            if hour in [12, 13, 18, 19, 20]:  # Lunch and evening peak
                time_multiplier *= 1.2
            
            # Apply multipliers
            reach = int(base_reach * time_multiplier * random.uniform(0.7, 1.4))
            impressions = int(reach * random.uniform(1.2, 2.5))
            
            # Engagement breakdown
            total_engagement = int(base_engagement * time_multiplier * random.uniform(0.6, 1.5))
            
            likes = int(total_engagement * random.uniform(0.7, 0.85))
            comments = int(total_engagement * random.uniform(0.05, 0.15))
            shares = int(total_engagement * random.uniform(0.03, 0.12))
            saves = int(total_engagement * random.uniform(0.02, 0.08))
            
            # Clicks and conversions
            clicks = int(impressions * random.uniform(0.008, 0.025))
            conversions = int(clicks * random.uniform(0.01, 0.05))
            
            # Create post timestamp
            post_time = date.replace(hour=hour, minute=random.randint(0, 59))
            
            data.append({
                'date': post_time.strftime('%Y-%m-%d'),
                'timestamp': post_time,
                'content_type': content_type,
                'category': category,
                'reach': reach,
                'impressions': impressions,
                'likes': likes,
                'comments': comments,
                'shares': shares,
                'saves': saves,
                'clicks': clicks,
                'conversions': conversions,
                'hour': hour,
                'day_of_week': date.strftime('%A'),
                'is_weekend': day_of_week >= 5
            })
    
    df = pd.DataFrame(data)
    
    # Calculate derived metrics
    df['engagement'] = df['likes'] + df['comments'] + df['shares'] + df['saves']
    df['engagement_rate'] = (df['engagement'] / df['reach'] * 100).round(2)
    df['click_through_rate'] = (df['clicks'] / df['impressions'] * 100).round(3)
    df['conversion_rate'] = (df['conversions'] / df['clicks'] * 100).round(2)
    
    return df

def generate_audience_demographics():
    """Generate sample audience demographics data"""
    
    age_groups = ['18-24', '25-34', '35-44', '45-54', '55+']
    genders = ['Female', 'Male', 'Non-binary']
    locations = ['United States', 'Canada', 'United Kingdom', 'Australia', 'Germany', 'France', 'Other']
    interests = ['Design', 'Art', 'Photography', 'Marketing', 'Technology', 'Fashion', 'Travel', 'Food']
    
    data = []
    
    # Age groups
    total_audience = 50000
    age_distribution = [0.25, 0.35, 0.20, 0.12, 0.08]
    
    for i, age_group in enumerate(age_groups):
        count = int(total_audience * age_distribution[i])
        data.append({
            'segment_type': 'Age Group',
            'segment_value': age_group,
            'audience_count': count,
            'percentage': age_distribution[i] * 100,
            'engagement_rate': random.uniform(1.5, 4.5)
        })
    
    # Gender distribution
    gender_distribution = [0.58, 0.40, 0.02]
    for i, gender in enumerate(genders):
        count = int(total_audience * gender_distribution[i])
        data.append({
            'segment_type': 'Gender',
            'segment_value': gender,
            'audience_count': count,
            'percentage': gender_distribution[i] * 100,
            'engagement_rate': random.uniform(2.0, 4.0)
        })
    
    return pd.DataFrame(data)

if __name__ == "__main__":
    # Generate and save sample data
    creative_data = generate_sample_creative_data()
    audience_data = generate_audience_demographics()
    
    # Save as CSV files
    creative_data.to_csv('sample_creative_data.csv', index=False)
    audience_data.to_csv('sample_audience_data.csv', index=False)
    
    print(f"Generated {len(creative_data)} creative content records")
    print(f"Generated {len(audience_data)} audience demographic records")
    print("\nCreative data preview:")
    print(creative_data.head())
    print("\nAudience data preview:")
    print(audience_data.head())